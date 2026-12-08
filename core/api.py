"""JSON uç noktaları. Hepsi oturum ister; POST istekleri CSRF korumalıdır."""
import json
import re
from datetime import timedelta
from functools import wraps

from django.db import IntegrityError, transaction
from django.db.models import Q, Sum
from django.http import Http404, JsonResponse
from django.shortcuts import get_object_or_404
from django.utils import timezone
from django.views.decorators.http import require_GET, require_POST

from accounts import ratelimit

from .models import (
    ExamAttempt,
    Language,
    Level,
    PointEvent,
    Question,
    ReadingPassage,
    SpeakingSession,
    Unit,
    UserVocabProgress,
    VocabularyItem,
    WordForm,
)
from .services import adaptive_test, ai_coach, exams, srs
from .services import progress as rules
from .services.text import is_correct, matches, words_in

MAX_TEXT = 2000
MAX_DIALOGUE_TURNS = 12
DAY = 24 * 60 * 60


class ApiError(Exception):
    def __init__(self, message, status=400):
        super().__init__(message)
        self.status = status


def error(message, status=400):
    return JsonResponse({"error": message}, status=status)


def api(view):
    @wraps(view)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return error("Oturum açman gerekiyor.", 401)
        try:
            return JsonResponse(view(request, *args, **kwargs))
        except ApiError as exc:
            return error(str(exc), exc.status)
        except ai_coach.QuotaExceeded as exc:
            return error(str(exc), 429)
        except ai_coach.AIError as exc:
            return error(str(exc), 503)
        except (Http404, ExamAttempt.DoesNotExist):
            return error("Bulunamadı.", 404)

    return wrapper


def get_api(view):
    return require_GET(api(view))


def post_api(view):
    return require_POST(api(view))


# --- girdi okuma ---

def body(request):
    try:
        data = json.loads(request.body or b"{}")
    except ValueError as exc:
        raise ApiError("Geçersiz istek.") from exc
    if not isinstance(data, dict):
        raise ApiError("Geçersiz istek.")
    return data


def language_of(source):
    language = source.get("language")
    if language not in Language.values:
        raise ApiError("Dil seçimi geçersiz.")
    return language


def text_of(data, key="text"):
    value = data.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ApiError("Cevap boş olamaz.")
    if len(value) > MAX_TEXT:
        raise ApiError("Cevap çok uzun.")
    return value.strip()


def answers_of(data):
    answers = data.get("answers")
    if not isinstance(answers, dict):
        raise ApiError("Cevaplar eksik.")
    return answers


# --- çıktı biçimleri ---

def question_json(question):
    """Doğru cevap ve açıklama bilerek gönderilmez."""
    return {
        "id": question.pk,
        "skill": question.skill_type,
        "prompt": question.prompt_text,
        # Seslendirme tarayıcıda yapıldığı için dinleme metni istemciye gitmek zorunda.
        "audio": question.audio_script,
        "options": question.options,
    }


def vocab_json(item, progress=None):
    return {
        "id": item.pk,
        "word": item.word,
        "language": item.language,
        "level": item.cefr_level,
        "unit": item.unit_id,
        "part_of_speech": item.part_of_speech,
        "german": item.german_meta,
        "definition": item.definition_target,
        "translation": item.translation_tr,
        "examples": item.examples,
        "collocations": item.collocations,
        "note": item.usage_note,
        "mastery": progress.mastery_level if progress else None,
    }


# --- panel ---

@get_api
def overview(request):
    language = language_of(request.GET)
    user = request.user
    states = rules.unit_states(user, language)
    profile = rules.get_profile(user, language)
    return {
        "level": profile.current_level,
        "exam_estimate": profile.estimated_exam_score,
        "streak": rules.current_streak(profile),
        "points": user.point_events.aggregate(total=Sum("points"))["total"] or 0,
        "placement_done": user.exam_attempts.filter(
            kind=ExamAttempt.Kind.PLACEMENT, language=language, finished_at__isnull=False
        ).exists(),
        "due_words": user.vocab_progress.filter(
            vocab__language=language, next_review_at__lte=timezone.now()
        ).count(),
        "units": [
            {
                "id": unit.pk,
                "level": unit.level,
                "title": unit.title,
                "unlocked": unlocked,
                "completed": bool(progress and progress.is_completed),
            }
            for unit, progress, unlocked in states
        ],
    }


# --- seviye testi ---

def placement_json(attempt, question):
    if question is None:
        return {
            "finished": True,
            "level": attempt.result_level,
            "score": attempt.score,
            "exam_estimate": adaptive_test.EXAM_ESTIMATES[attempt.language][attempt.result_level],
        }
    return {
        "finished": False,
        "attempt": attempt.pk,
        "step": len(attempt.state["history"]) + 1,
        "total": adaptive_test.TOTAL_STEPS,
        "question": question_json(question),
    }


@post_api
def placement_start(request):
    language = language_of(body(request))
    if not ratelimit.hit("placement", request.user.pk, language, limit=5, window=DAY):
        raise ApiError("Bugün bu testi çok kez başlattın. Yarın tekrar dene.", 429)
    try:
        attempt, question = adaptive_test.start(request.user, language)
    except LookupError as exc:
        raise ApiError(str(exc), 409) from exc
    return placement_json(attempt, question)


@post_api
def placement_answer(request, attempt_id):
    data = body(request)
    attempt = get_object_or_404(
        ExamAttempt, pk=attempt_id, user=request.user, kind=ExamAttempt.Kind.PLACEMENT, finished_at=None
    )
    question_id = attempt.state.get("current")
    if data.get("question") != question_id:
        raise ApiError("Bu soru zaten cevaplandı.", 409)
    question = get_object_or_404(Question, pk=question_id)
    answer = data.get("answer")
    answer = answer[:MAX_TEXT] if isinstance(answer, str) else ""

    if question.skill_type == Question.Skill.SPEAKING_PROMPT:
        correct = _free_answer_passes(request.user, question, answer)
    else:
        correct = is_correct(question, answer)
    try:
        attempt, upcoming = adaptive_test.answer(attempt.pk, request.user, question_id, correct)
    except LookupError as exc:
        raise ApiError(str(exc), 409) from exc
    return placement_json(attempt, upcoming)


def _free_answer_passes(user, question, answer):
    words = words_in(answer)
    if not rules.speaking_is_long_enough(words, question.level):
        return False
    try:
        return ai_coach.meets_criteria(
            user, question.language, question.level, question.prompt_text, question.correct_answer, answer
        )
    except ai_coach.AIError:
        return True  # AI yoksa yeterli uzunluktaki cevap kabul edilir.


# --- üniteler ---

def open_unit(request, unit_id):
    unit = get_object_or_404(Unit, pk=unit_id)
    if not rules.is_unlocked(request.user, unit):
        raise ApiError("Bu ünite henüz kilitli.", 403)
    return unit


def progress_json(progress):
    return {
        "story_read": progress.story_read,
        "exam_score": progress.exam_score,
        "speaking_completed": progress.speaking_completed,
        "completed": progress.is_completed,
    }


@get_api
def unit_detail(request, unit_id):
    unit = open_unit(request, unit_id)
    known = {p.vocab_id: p for p in request.user.vocab_progress.filter(vocab__unit=unit)}
    speaking = unit.questions.filter(skill_type=Question.Skill.SPEAKING_PROMPT).first()
    return {
        "id": unit.pk,
        "language": unit.language,
        "level": unit.level,
        "title": unit.title,
        "story": unit.story_content,
        "grammar": unit.grammar_notes,
        "vocabulary": [vocab_json(v, known.get(v.pk)) for v in unit.vocabularies.order_by("pk")],
        "exam": [question_json(q) for q in exams.graded_questions(unit)],
        "speaking": question_json(speaking) if speaking else None,
        "speaking_min_words": rules.SPEAKING_MIN_WORDS[unit.level],
        "progress": progress_json(rules.unit_progress(request.user, unit)),
    }


@post_api
def unit_story_read(request, unit_id):
    progress = rules.unit_progress(request.user, open_unit(request, unit_id))
    progress.story_read = True
    progress.save(update_fields=["story_read"])
    rules.record_study(request.user, progress.unit.language)
    return {"progress": progress_json(progress)}


@post_api
def unit_exam(request, unit_id):
    unit = open_unit(request, unit_id)
    score, results, progress, points = exams.submit_unit_exam(request.user, unit, answers_of(body(request)))
    return {"score": score, "results": results, "points": points, "progress": progress_json(progress)}


@post_api
def unit_speaking(request, unit_id):
    unit = open_unit(request, unit_id)
    answer = text_of(body(request))
    if not rules.speaking_is_long_enough(words_in(answer), unit.level):
        raise ApiError(f"En az {rules.SPEAKING_MIN_WORDS[unit.level]} kelimelik bir cevap ver.")
    task = unit.questions.filter(skill_type=Question.Skill.SPEAKING_PROMPT).first()
    topic = task.prompt_text if task else unit.title

    # Görevin tamamlanması AI'a bağlı değildir; geri bildirim ek olarak gelir.
    feedback, notice = {}, ""
    try:
        feedback = ai_coach.coach_feedback(request.user, unit.language, unit.level, topic, answer)
    except ai_coach.AIError as exc:
        notice = str(exc)
    _save_coach_session(request.user, unit.language, unit.level, topic, answer, feedback)

    progress = rules.unit_progress(request.user, unit)
    progress.speaking_completed = True
    progress.save(update_fields=["speaking_completed"])
    points = rules.award_speaking(request.user) + rules.refresh_completion(progress)
    rules.record_study(request.user, unit.language)
    return {"feedback": feedback, "notice": notice, "points": points, "progress": progress_json(progress)}


# --- checkpoint ---

@post_api
def checkpoint_start(request):
    language = language_of(body(request))
    if not ratelimit.hit("checkpoint", request.user.pk, language, limit=3, window=DAY):
        raise ApiError("Checkpoint sınavına günde en fazla 3 kez girebilirsin.", 429)
    try:
        attempt, questions = exams.start_checkpoint(request.user, language)
    except LookupError as exc:
        raise ApiError(str(exc), 409) from exc
    return {
        "attempt": attempt.pk,
        "level": attempt.level,
        "pass_score": exams.CHECKPOINT_PASS_SCORE,
        "questions": [question_json(q) for q in questions],
    }


@post_api
def checkpoint_submit(request, attempt_id):
    attempt, passed, results, points = exams.submit_checkpoint(attempt_id, request.user, answers_of(body(request)))
    return {
        "score": attempt.score,
        "passed": passed,
        "results": results,
        "points": points,
        "level": rules.get_profile(request.user, attempt.language).current_level,
    }


# --- kelime ---

def visible_words(user, language):
    """Ünite kelimeleri ve kullanıcının kendi listesine eklediği kelimeler."""
    return VocabularyItem.objects.filter(language=language).filter(
        Q(unit__isnull=False) | Q(pk__in=user.vocab_progress.values("vocab_id"))
    )


def visible_word(request, vocab_id):
    item = get_object_or_404(VocabularyItem, pk=vocab_id)
    return get_object_or_404(visible_words(request.user, item.language), pk=item.pk)


@get_api
def vocab_list(request):
    language = language_of(request.GET)
    words = visible_words(request.user, language)
    if request.GET.get("level") in Level.values:
        words = words.filter(cefr_level=request.GET["level"])
    if request.GET.get("unit", "").isdigit():
        words = words.filter(unit_id=int(request.GET["unit"]))
    query = request.GET.get("q", "").strip()[:60]
    if query:
        words = words.filter(Q(word__icontains=query) | Q(translation_tr__icontains=query))
    known = {p.vocab_id: p for p in request.user.vocab_progress.filter(vocab__language=language)}
    items = [vocab_json(w, known.get(w.pk)) for w in words]
    status = request.GET.get("status")
    if status == "new":
        items = [i for i in items if i["mastery"] is None]
    elif status in ("0", "1", "2", "3"):
        items = [i for i in items if i["mastery"] == int(status)]
    return {"words": items}


@get_api
def vocab_review_queue(request):
    """Zamanı gelmiş kelimeler, ardından hiç çalışılmamış ünite kelimeleri."""
    language = language_of(request.GET)
    user = request.user
    due = list(
        user.vocab_progress.filter(vocab__language=language, next_review_at__lte=timezone.now())
        .select_related("vocab")
        .order_by("next_review_at")[:20]
    )
    cards = [vocab_json(p.vocab, p) for p in due]
    if len(cards) < 20:
        open_units = [u.pk for u, _, unlocked in rules.unit_states(user, language) if unlocked]
        fresh = (
            VocabularyItem.objects.filter(unit_id__in=open_units)
            .exclude(pk__in=user.vocab_progress.values("vocab_id"))
            .order_by("unit_id", "pk")[: 20 - len(cards)]
        )
        cards += [vocab_json(w) for w in fresh]
    return {"cards": cards}


@post_api
def vocab_rate(request, vocab_id):
    rating = body(request).get("rating")
    if rating not in srs.RATINGS:
        raise ApiError("Geçersiz değerlendirme.")
    progress, points = srs.review(request.user, visible_word(request, vocab_id), rating)
    return {"mastery": progress.mastery_level, "next_review_at": progress.next_review_at, "points": points}


@post_api
def vocab_type(request, vocab_id):
    """Yazarak test: cevap sunucuda kontrol edilir."""
    item = visible_word(request, vocab_id)
    answer = text_of(body(request), "answer")
    accepted = item.word
    if item.german_meta.get("article"):
        accepted += f" | {item.german_meta['article']} {item.word}"
    correct = matches(answer, accepted)
    progress, points = srs.review(request.user, item, srs.KNOWN if correct else srs.AGAIN)
    return {"correct": correct, "word": item.word, "mastery": progress.mastery_level, "points": points}


@post_api
def vocab_add(request, vocab_id):
    item = get_object_or_404(VocabularyItem, pk=vocab_id)
    _, created = UserVocabProgress.objects.get_or_create(user=request.user, vocab=item)
    return {"added": created}


# --- okuma ---

@get_api
def reading_list(request):
    language = language_of(request.GET)
    read = set(request.user.point_events.filter(reason="reading").values_list("reference", flat=True))
    passages = sorted(
        ReadingPassage.objects.filter(language=language), key=lambda p: (rules.level_index(p.level), p.pk)
    )
    return {
        "passages": [
            {
                "id": p.pk,
                "level": p.level,
                "title": p.title,
                "minutes": p.estimated_minutes,
                "done": str(p.pk) in read,
            }
            for p in passages
        ]
    }


@get_api
def reading_detail(request, passage_id):
    passage = get_object_or_404(ReadingPassage, pk=passage_id)
    return {
        "id": passage.pk,
        "language": passage.language,
        "level": passage.level,
        "title": passage.title,
        "content": passage.content,
        "questions": [
            {"prompt": q["prompt"], "options": q["options"]} for q in passage.comprehension_questions
        ],
    }


@post_api
def reading_submit(request, passage_id):
    passage = get_object_or_404(ReadingPassage, pk=passage_id)
    answers = body(request).get("answers")
    questions = passage.comprehension_questions
    if not isinstance(answers, list) or len(answers) != len(questions) or not all(answers):
        raise ApiError("Tüm soruları cevapla.")
    results = [
        {"correct": given == q["answer"], "answer": q["answer"], "explanation": q["explanation"]}
        for given, q in zip(answers, questions)
    ]
    points = rules.award(request.user, "reading", passage.pk)
    rules.record_study(request.user, passage.language)
    return {"results": results, "points": points}


@post_api
def reading_lookup(request, passage_id):
    passage = get_object_or_404(ReadingPassage, pk=passage_id)
    word = text_of(body(request), "word")
    form = word.casefold()
    # Yalnızca metinde geçen kelimeler: sonuçlar tüm kullanıcılarla paylaşılan sözlüğe yazılır.
    sentences = re.split(r"(?<=[.!?“”])\s+", passage.content)
    sentence = next((s for s in sentences if form in (w.casefold() for w in words_in(s))), None)
    if sentence is None or len(word) > 40:
        raise ApiError("Bu kelime metinde geçmiyor.")

    item = _find_word(passage.language, form)
    if item is None:
        entry = ai_coach.define_word(request.user, passage.language, word, sentence)
        item = _store_word(passage, form, entry)
    progress = request.user.vocab_progress.filter(vocab=item).first()
    return {"word": vocab_json(item, progress)}


def _find_word(language, form):
    known = WordForm.objects.filter(language=language, form=form).select_related("vocab").first()
    if known:
        return known.vocab
    return VocabularyItem.objects.filter(language=language, word__iexact=form).first()


def _store_word(passage, form, entry):
    item = VocabularyItem.objects.filter(language=passage.language, word__iexact=entry["word"]).first()
    if item is None:
        entry["cefr_level"] = entry["cefr_level"] or passage.level
        try:
            with transaction.atomic():
                item = VocabularyItem.objects.create(language=passage.language, unit=None, **entry)
        except IntegrityError:  # aynı anda başka biri ekledi
            item = VocabularyItem.objects.get(
                language=passage.language, unit=None, word__iexact=entry["word"]
            )
    WordForm.objects.get_or_create(language=passage.language, form=form, defaults={"vocab": item})
    return item


# --- speaking ---

@get_api
def speaking_options(request):
    language = language_of(request.GET)
    level = rules.get_profile(request.user, language).current_level
    prompts = Question.objects.filter(
        language=language, level=level, skill_type=Question.Skill.SPEAKING_PROMPT
    ).order_by("pk")
    return {
        "level": level,
        "prompts": [{"id": q.pk, "prompt": q.prompt_text} for q in prompts],
        "scenarios": [{"key": key, "title": title} for key, (title, _) in ai_coach.SCENARIOS[language].items()],
    }


def _save_coach_session(user, language, level, topic, answer, feedback):
    SpeakingSession.objects.create(
        user=user,
        language=language,
        level=level,
        mode=SpeakingSession.Mode.COACH,
        topic=topic[:200],
        transcript=[{"role": "user", "text": answer}],
        ai_feedback=feedback,
    )


@post_api
def speaking_coach(request):
    data = body(request)
    task = get_object_or_404(
        Question,
        pk=data.get("prompt") if isinstance(data.get("prompt"), int) else None,
        skill_type=Question.Skill.SPEAKING_PROMPT,
    )
    answer = text_of(data)
    feedback = ai_coach.coach_feedback(request.user, task.language, task.level, task.prompt_text, answer)
    _save_coach_session(request.user, task.language, task.level, task.prompt_text, answer, feedback)
    points = 0
    if rules.speaking_is_long_enough(words_in(answer), task.level):
        points = rules.award_speaking(request.user)
    rules.record_study(request.user, task.language)
    return {"feedback": feedback, "points": points}


@post_api
def speaking_dialogue(request):
    data = body(request)
    answer = text_of(data)
    session_id = data.get("session")
    if session_id is not None:
        session = get_object_or_404(
            SpeakingSession,
            pk=session_id if isinstance(session_id, int) else None,
            user=request.user,
            mode=SpeakingSession.Mode.DIALOGUE,
        )
        scenario = session.ai_feedback.get("scenario")
    else:
        language = language_of(data)
        scenario = data.get("scenario")
        if scenario not in ai_coach.SCENARIOS[language]:
            raise ApiError("Senaryo geçersiz.")
        session = SpeakingSession(
            user=request.user,
            language=language,
            level=rules.get_profile(request.user, language).current_level,
            mode=SpeakingSession.Mode.DIALOGUE,
            topic=ai_coach.SCENARIOS[language][scenario][0],
            ai_feedback={"scenario": scenario, "tips": []},
        )

    turns = sum(1 for turn in session.transcript if turn["role"] == "user")
    if turns >= MAX_DIALOGUE_TURNS:
        raise ApiError("Bu diyalog tamamlandı. Yeni bir senaryo başlat.", 409)
    history = session.transcript + [{"role": "user", "text": answer}]
    reply, tip = ai_coach.dialogue_reply(request.user, session.language, session.level, scenario, history)
    session.transcript = history + [{"role": "model", "text": reply}]
    if tip:
        session.ai_feedback["tips"].append(tip)
    session.save()
    rules.record_study(request.user, session.language)
    return {"session": session.pk, "reply": reply, "tip": tip, "turns_left": MAX_DIALOGUE_TURNS - turns - 1}


# --- liderlik ---

def _ranking(events, user):
    totals = list(
        events.filter(user__is_active=True, user__is_staff=False)
        .values("user_id", "user__username")
        .annotate(total=Sum("points"))
        .order_by("-total", "user__username")
    )
    rows = [
        {"rank": rank, "username": row["user__username"], "points": row["total"], "me": row["user_id"] == user.pk}
        for rank, row in enumerate(totals, start=1)
    ]
    return {"top": rows[:50], "me": next((row for row in rows if row["me"]), None)}


@get_api
def leaderboard(request):
    today = timezone.localtime().replace(hour=0, minute=0, second=0, microsecond=0)
    week_start = today - timedelta(days=today.weekday())
    return {
        "week": _ranking(PointEvent.objects.filter(created_at__gte=week_start), request.user),
        "all_time": _ranking(PointEvent.objects.all(), request.user),
    }
