"""Ünite geçiş sınavı ve checkpoint (seviye atlama) sınavı."""
import random

from django.db import transaction
from django.utils import timezone

from ..models import ExamAttempt, Question, Unit
from . import progress as rules
from .text import is_correct

CHECKPOINT_PASS_SCORE = 85
CHECKPOINT_SIZE = 15


def graded_questions(unit):
    return unit.questions.exclude(skill_type="speaking_prompt").order_by("pk")


def grade(questions, answers, reveal=True):
    """(yüzde, soru bazında sonuç). Cevaplanmayan soru yanlış sayılır."""
    results = []
    for question in questions:
        correct = is_correct(question, answers.get(str(question.pk)))
        result = {"id": question.pk, "correct": correct}
        if reveal:
            result["answer"] = question.correct_answer.split(" | ")[0]
            result["explanation"] = question.explanation
        results.append(result)
    score = round(100 * sum(r["correct"] for r in results) / len(results)) if results else 0
    return score, results


def submit_unit_exam(user, unit, answers):
    score, results = grade(graded_questions(unit), answers)
    progress = rules.unit_progress(user, unit)
    progress.exam_score = max(progress.exam_score, score)  # kötü bir tekrar geçmiş başarıyı silmez
    progress.save(update_fields=["exam_score"])
    points = rules.refresh_completion(progress)
    rules.record_study(user, unit.language)
    return score, results, progress, points


def start_checkpoint(user, language):
    level = rules.get_profile(user, language).current_level
    if not Unit.objects.filter(language=language, level=level).exists():
        raise LookupError("Bu seviyede henüz ünite yok.")
    pool = list(
        Question.objects.filter(language=language, level=level)
        .exclude(skill_type="speaking_prompt")
        .values_list("pk", flat=True)
    )
    chosen = random.sample(pool, min(CHECKPOINT_SIZE, len(pool)))
    attempt = ExamAttempt.objects.create(
        user=user,
        kind=ExamAttempt.Kind.CHECKPOINT,
        language=language,
        level=level,
        state={"questions": chosen},
    )
    return attempt, questions_of(attempt)


def questions_of(attempt):
    by_id = Question.objects.in_bulk(attempt.state["questions"])
    return [by_id[pk] for pk in attempt.state["questions"] if pk in by_id]


@transaction.atomic
def submit_checkpoint(attempt_id, user, answers):
    attempt = ExamAttempt.objects.select_for_update().get(
        pk=attempt_id, user=user, kind=ExamAttempt.Kind.CHECKPOINT, finished_at=None
    )
    # Doğru cevaplar gösterilmez: aksi halde tekrar deneyerek sınav ezberlenebilir.
    score, results = grade(questions_of(attempt), answers, reveal=False)
    attempt.score = score
    attempt.finished_at = timezone.now()
    attempt.save(update_fields=["score", "finished_at"])

    passed = score >= CHECKPOINT_PASS_SCORE
    points = 0
    if passed:
        for unit in Unit.objects.filter(language=attempt.language, level=attempt.level):
            progress = rules.unit_progress(user, unit)
            progress.is_completed = True
            progress.save(update_fields=["is_completed"])
        rules.advance_level(user, attempt.language)
        points = rules.award(user, "checkpoint", f"{attempt.language}:{attempt.level}")
    rules.record_study(user, attempt.language)
    return attempt, passed, results, points
