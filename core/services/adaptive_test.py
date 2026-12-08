"""Adaptif seviye tespiti.

B1'den başlar. Arka arkaya 2 doğru bir basamak çıkarır, 1 yanlış bir basamak indirir.
Çoktan seçmeli sorulara ek olarak bir okuma, bir yazma (dictation) ve bir serbest cevap içerir.
"""
import random

from django.db import transaction
from django.utils import timezone

from ..models import ExamAttempt, Question
from . import progress as rules

TOTAL_STEPS = 14
START_LEVEL = "B1"
SPECIAL_STEPS = {4: "reading_inference", 8: "listening_dictation", TOTAL_STEPS: "speaking_prompt"}
GENERAL_SKILLS = ["vocab", "grammar"]
EXAM_ESTIMATES = {
    "en": {"A1": None, "A2": "IELTS 3.0 - 3.5", "B1": "IELTS 4.0 - 5.0", "B2": "IELTS 5.5 - 6.5", "C1": "IELTS 7.0 - 8.0"},
    "de": {level: f"Goethe {level}" for level in rules.LEVELS},
}


def _pick(attempt, level, step):
    """Güncel basamakta sorulmamış bir soru; havuz tükenirse en yakın basamaktan."""
    asked = [entry["question"] for entry in attempt.state["history"]]
    wanted = [SPECIAL_STEPS[step]] if step in SPECIAL_STEPS else GENERAL_SKILLS
    pool = Question.objects.filter(unit=None, language=attempt.language).exclude(pk__in=asked)
    nearest = sorted(rules.LEVELS, key=lambda l: abs(rules.level_index(l) - rules.level_index(level)))
    for candidate_level in nearest:
        at_level = pool.filter(level=candidate_level)
        choices = list(at_level.filter(skill_type__in=wanted))
        if choices:
            return random.choice(choices)
    return pool.exclude(skill_type="speaking_prompt").order_by("?").first()


def start(user, language):
    attempt = ExamAttempt(
        user=user,
        kind=ExamAttempt.Kind.PLACEMENT,
        language=language,
        level=START_LEVEL,
        state={"history": [], "streak": 0},
    )
    question = _pick(attempt, START_LEVEL, 1)
    if question is None:
        raise LookupError("Seviye testi soru havuzu boş. seed_curriculum çalıştırılmalı.")
    attempt.state["current"] = question.pk
    attempt.save()
    return attempt, question


def next_step(level, streak, correct):
    """(yeni basamak, yeni seri)"""
    index = rules.level_index(level)
    if not correct:
        return rules.LEVELS[max(index - 1, 0)], 0
    if streak + 1 >= 2:
        return rules.LEVELS[min(index + 1, len(rules.LEVELS) - 1)], 0
    return level, streak + 1


def estimate_level(history):
    """En az 2 doğru ve %60 başarı gösterilen en yüksek basamak."""
    for level in reversed(rules.LEVELS):
        results = [entry["correct"] for entry in history if entry["level"] == level]
        if sum(results) >= 2 and sum(results) / len(results) >= 0.6:
            return level
    return "A1"


@transaction.atomic
def answer(attempt_id, user, question_id, correct):
    """Cevabı işler. (deneme, sıradaki soru | None) döner; soru eskimişse LookupError."""
    attempt = ExamAttempt.objects.select_for_update().get(
        pk=attempt_id, user=user, kind=ExamAttempt.Kind.PLACEMENT, finished_at=None
    )
    state = attempt.state
    if state.get("current") != question_id:
        raise LookupError("Bu soru zaten cevaplandı.")
    question = Question.objects.get(pk=question_id)
    state["history"].append({"question": question_id, "level": question.level, "correct": bool(correct)})
    attempt.level, state["streak"] = next_step(attempt.level, state["streak"], correct)

    step = len(state["history"]) + 1
    upcoming = _pick(attempt, attempt.level, step) if step <= TOTAL_STEPS else None
    state["current"] = upcoming.pk if upcoming else None
    if upcoming is None:
        _finish(attempt)
    attempt.save()
    return attempt, upcoming


def _finish(attempt):
    history = attempt.state["history"]
    attempt.result_level = estimate_level(history)
    attempt.score = round(100 * sum(e["correct"] for e in history) / len(history))
    attempt.finished_at = timezone.now()
    profile = rules.get_profile(attempt.user, attempt.language)
    profile.current_level = attempt.result_level
    profile.estimated_exam_score = EXAM_ESTIMATES[attempt.language][attempt.result_level]
    profile.save(update_fields=["current_level", "estimated_exam_score"])
    rules.record_study(attempt.user, attempt.language)
