from io import StringIO

from django.core.management import call_command
from django.db import IntegrityError
from django.test import TestCase
from django.urls import reverse

from accounts.models import User

from .models import PointEvent, Question, ReadingPassage, Unit, VocabularyItem


class DashboardTests(TestCase):
    def test_visitor_sees_signup(self):
        self.assertContains(self.client.get(reverse("dashboard")), reverse("signup"))

    def test_member_sees_points(self):
        user = User.objects.create_user("deniz", "d@example.com", "x-Test-parola-1")
        PointEvent.objects.create(user=user, points=137, reason="unit", reference="1")
        self.client.force_login(user)
        self.assertContains(self.client.get(reverse("dashboard")), "137")


class PointEventTests(TestCase):
    def test_same_unit_cannot_score_twice(self):
        user = User.objects.create_user("deniz", "d@example.com", "x-Test-parola-1")
        PointEvent.objects.create(user=user, points=100, reason="unit", reference="1")
        with self.assertRaises(IntegrityError):
            PointEvent.objects.create(user=user, points=100, reason="unit", reference="1")


class SeedCurriculumTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_curriculum", stdout=StringIO())

    def counts(self):
        return [model.objects.count() for model in (Unit, VocabularyItem, Question, ReadingPassage)]

    def test_running_twice_adds_nothing(self):
        before = self.counts()
        call_command("seed_curriculum", stdout=StringIO())
        self.assertEqual(self.counts(), before)

    def test_every_unit_is_complete(self):
        self.assertEqual(Unit.objects.count(), 6)
        for unit in Unit.objects.all():
            skills = list(unit.questions.values_list("skill_type", flat=True))
            self.assertEqual(len(skills), 11, unit)
            self.assertEqual(skills.count("speaking_prompt"), 1, unit)
            self.assertIn("listening_dictation", skills, unit)
            self.assertTrue(3 <= len(unit.passages.get().comprehension_questions) <= 5, unit)

    def test_choices_are_distinct_and_contain_the_answer(self):
        for question in Question.objects.exclude(options=[]):
            self.assertIn(question.correct_answer, question.options, question)
            self.assertEqual(len(set(question.options)), len(question.options), question)
        for passage in ReadingPassage.objects.all():
            for item in passage.comprehension_questions:
                self.assertIn(item["answer"], item["options"], passage)

    def test_correct_answer_is_not_always_first(self):
        positions = {q.options.index(q.correct_answer) for q in Question.objects.exclude(options=[])}
        self.assertEqual(positions, {0, 1, 2})

    def test_placement_pool_covers_adaptive_test(self):
        # B1'de test en çok oyalandığı için daha geniş havuz gerekir.
        for language in ("en", "de"):
            for level, minimum in (("A1", 8), ("A2", 8), ("B1", 10), ("B2", 8), ("C1", 8)):
                pool = Question.objects.filter(unit=None, language=language, level=level)
                self.assertGreaterEqual(pool.exclude(skill_type="speaking_prompt").count(), minimum, (language, level))
                self.assertTrue(pool.filter(skill_type="speaking_prompt").exists())
