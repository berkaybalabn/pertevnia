"""Aralıklı tekrar."""
from datetime import timedelta

from django.db import transaction
from django.utils import timezone

from ..models import UserVocabProgress
from . import progress as rules

AGAIN, HARD, KNOWN = "again", "hard", "known"
RATINGS = (AGAIN, HARD, KNOWN)
KNOWN_INTERVALS = {1: timedelta(days=1), 2: timedelta(days=3), 3: timedelta(days=14)}


@transaction.atomic
def review(user, vocab, rating):
    """(ilerleme, kazanılan puan) döner. Puan yalnızca zamanı gelmiş doğru tekrarda verilir."""
    UserVocabProgress.objects.get_or_create(user=user, vocab=vocab)
    item = UserVocabProgress.objects.select_for_update().get(user=user, vocab=vocab)
    now = timezone.now()
    was_due = item.next_review_at <= now
    points = 0

    if rating == AGAIN:
        item.mastery_level = max(item.mastery_level - 1, 0)
        item.wrong_count += 1
        item.next_review_at = now + timedelta(minutes=10)
    elif rating == HARD:
        item.mastery_level = max(item.mastery_level, 1)
        item.next_review_at = now + timedelta(days=1)
    else:
        # Erken tekrar ustalık seviyesini yükseltmez.
        if was_due:
            item.mastery_level = min(item.mastery_level + 1, 3)
            item.correct_count += 1
            item.next_review_at = now + KNOWN_INTERVALS[item.mastery_level]
            points = rules.award(user, "vocab_review", f"{vocab.pk}:{item.correct_count}")
    item.save()
    rules.record_study(user, vocab.language)
    return item, points
