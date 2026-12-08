"""Kilit, ünite tamamlama, puan ve seri kuralları."""
from datetime import timedelta

from django.db import IntegrityError, transaction
from django.utils import timezone

from ..models import LanguageProfile, Level, PointEvent, Unit, UserUnitProgress

LEVELS = list(Level.values)
UNIT_PASS_SCORE = 80
POINTS = {"unit": 100, "checkpoint": 200, "vocab_review": 2, "reading": 20, "speaking": 10}
SPEAKING_AWARDS_PER_DAY = 5
SPEAKING_MIN_WORDS = {"A1": 8, "A2": 12, "B1": 20, "B2": 30, "C1": 40}


def level_index(level):
    return LEVELS.index(level)


def get_profile(user, language):
    return LanguageProfile.objects.get_or_create(user=user, language=language)[0]


def award(user, reason, reference):
    """Aynı (sebep, referans) için yalnızca bir kez puan verir. Verilen puanı döner."""
    try:
        with transaction.atomic():
            PointEvent.objects.create(
                user=user, reason=reason, reference=str(reference), points=POINTS[reason]
            )
    except IntegrityError:
        return 0
    return POINTS[reason]


def award_speaking(user):
    today = timezone.localdate().isoformat()
    for slot in range(SPEAKING_AWARDS_PER_DAY):
        points = award(user, "speaking", f"{today}:{slot}")
        if points:
            return points
    return 0


def record_study(user, language):
    profile = get_profile(user, language)
    today = timezone.localdate()
    if profile.last_studied_date == today:
        return profile
    continues = profile.last_studied_date == today - timedelta(days=1)
    profile.streak_count = profile.streak_count + 1 if continues else 1
    profile.last_studied_date = today
    profile.save(update_fields=["streak_count", "last_studied_date"])
    return profile


def current_streak(profile):
    """Bir günden uzun ara verildiyse saklanan seri geçersizdir."""
    if profile.last_studied_date and profile.last_studied_date >= timezone.localdate() - timedelta(days=1):
        return profile.streak_count
    return 0


def unit_states(user, language):
    """[(ünite, ilerleme | None, açık_mı)] — alt seviyeler açık, güncel seviye sırayla açılır."""
    profile = get_profile(user, language)
    current = level_index(profile.current_level)
    units = sorted(Unit.objects.filter(language=language), key=lambda u: (level_index(u.level), u.order))
    done = {p.unit_id: p for p in UserUnitProgress.objects.filter(user=user, unit__language=language)}

    states, previous_done = [], {}
    for unit in units:
        progress = done.get(unit.pk)
        completed = bool(progress and progress.is_completed)
        index = level_index(unit.level)
        unlocked = completed or index < current or (index == current and previous_done.get(unit.level, True))
        states.append((unit, progress, unlocked))
        previous_done[unit.level] = completed
    return states


def is_unlocked(user, unit):
    return any(u.pk == unit.pk and unlocked for u, _, unlocked in unit_states(user, unit.language))


def advance_level(user, language):
    """Güncel seviyenin tüm üniteleri bittiyse bir üst seviyeye geçer."""
    profile = get_profile(user, language)
    while level_index(profile.current_level) < len(LEVELS) - 1:
        units = Unit.objects.filter(language=language, level=profile.current_level)
        total = units.count()
        completed = UserUnitProgress.objects.filter(user=user, unit__in=units, is_completed=True).count()
        if not total or completed < total:
            break
        profile.current_level = LEVELS[level_index(profile.current_level) + 1]
        profile.save(update_fields=["current_level"])
    return profile


def unit_progress(user, unit):
    return UserUnitProgress.objects.get_or_create(user=user, unit=unit)[0]


def refresh_completion(progress):
    """Sınav ≥ %80 ve konuşma görevi tamam ise üniteyi bitirir. Kazanılan puanı döner."""
    if progress.is_completed:
        return 0
    if progress.exam_score < UNIT_PASS_SCORE or not progress.speaking_completed:
        return 0
    progress.is_completed = True
    progress.save(update_fields=["is_completed"])
    advance_level(progress.user, progress.unit.language)
    return award(progress.user, "unit", progress.unit_id)


def speaking_is_long_enough(words, level):
    needed = SPEAKING_MIN_WORDS[level]
    # Aynı kelimeyi tekrarlamak görevi tamamlamaz.
    return len(words) >= needed and len({w.casefold() for w in words}) >= needed // 2
