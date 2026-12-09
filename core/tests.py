from io import StringIO
from unittest import mock

from django.core.management import call_command
from django.db import IntegrityError
from django.test import TestCase
from django.urls import reverse

from accounts.models import User

from . import rls
from .models import PointEvent, Question, ReadingPassage, Unit, UserUnitProgress, VocabularyItem


class DashboardTests(TestCase):
    def test_visitor_sees_signup(self):
        self.assertContains(self.client.get(reverse("dashboard")), reverse("signup"))

    def test_member_gets_the_app_shell(self):
        self.client.force_login(User.objects.create_user("deniz", "d@example.com", "x-Test-parola-1"))
        self.assertContains(self.client.get(reverse("dashboard")), "js/dashboard.js")


class PageTests(TestCase):
    PAGES = ["units", "placement", "vocabulary", "speaking", "leaderboard"]

    def setUp(self):
        self.user = User.objects.create_user("deniz", "d@example.com", "x-Test-parola-1")

    def test_pages_need_login(self):
        for name in self.PAGES:
            response = self.client.get(reverse(name))
            self.assertRedirects(response, f"{reverse('login')}?next={reverse(name)}")

    def test_pages_render_with_language_and_csrf(self):
        self.client.force_login(self.user)
        for name in self.PAGES:
            response = self.client.get(reverse(name))
            self.assertContains(response, 'data-language="en"', msg_prefix=name)
            self.assertIn("csrftoken", response.cookies)

    def test_language_switch_is_remembered_and_stays_on_site(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse("set_language", args=["de"]), {"next": "https://kotu.example/"})
        self.assertRedirects(response, "/", fetch_redirect_response=False)
        self.assertContains(self.client.get(reverse("vocabulary")), 'data-language="de"')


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

    def test_inserting_a_unit_keeps_progress(self):
        # Yeni Ünite 1 eklenmeden önceki duruma dön: eski üniteler 1–8, ilerleme eski Ünite 1'de.
        Unit.objects.filter(language="en", level="A1", theme_tag="introductions").delete()
        old_units = Unit.objects.filter(language="en", level="A1").order_by("order")
        for unit in old_units:
            Unit.objects.filter(pk=unit.pk).update(order=unit.order - 1)
        routine = Unit.objects.get(language="en", level="A1", theme_tag="daily-routine")
        self.assertEqual(routine.order, 1)
        user = User.objects.create_user("deniz", "d@example.com", "x-Test-parola-1")
        UserUnitProgress.objects.create(user=user, unit=routine, is_completed=True)
        words = routine.vocabularies.count()
        call_command("seed_curriculum", stdout=StringIO())
        routine.refresh_from_db()
        self.assertEqual(routine.order, 2)
        self.assertEqual(routine.vocabularies.count(), words)
        self.assertTrue(UserUnitProgress.objects.filter(user=user, unit=routine, is_completed=True).exists())
        self.assertEqual(Unit.objects.get(language="en", level="A1", order=1).theme_tag, "introductions")

    def test_every_unit_is_complete(self):
        self.assertEqual(Unit.objects.count(), 49)
        for language in ("en", "de"):
            for level in ("A1", "A2", "B1"):
                units = Unit.objects.filter(language=language, level=level)
                size = 9 if (language, level) == ("en", "A1") else 8
                self.assertEqual(units.count(), size, (language, level))
                self.assertEqual(list(units.filter(is_checkpoint=True).values_list("order", flat=True)), [size])
        for unit in Unit.objects.all():
            skills = list(unit.questions.values_list("skill_type", flat=True))
            self.assertEqual(len(skills), 15, unit)
            self.assertGreaterEqual(unit.vocabularies.count(), 20, unit)
            self.assertEqual(skills.count("speaking_prompt"), 1, unit)
            self.assertIn("listening_dictation", skills, unit)
            for passage in unit.passages.all():
                self.assertTrue(3 <= len(passage.comprehension_questions) <= 5, unit)

    def test_removed_items_are_pruned(self):
        unit = Unit.objects.first()
        VocabularyItem.objects.create(unit=unit, language=unit.language, word="eskimiş kelime")
        Question.objects.create(unit=unit, language=unit.language, level=unit.level, prompt_text="eski soru")
        call_command("seed_curriculum", stdout=StringIO())
        self.assertFalse(unit.vocabularies.filter(word="eskimiş kelime").exists())
        self.assertFalse(unit.questions.filter(prompt_text="eski soru").exists())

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


class RowLevelSecurityTests(TestCase):
    def test_enables_rls_on_every_open_postgres_table(self):
        connection = mock.MagicMock(vendor="postgresql")
        connection.ops.quote_name = lambda name: f'"{name}"'
        cursor = connection.cursor.return_value.__enter__.return_value
        cursor.fetchall.return_value = [("core_unit",), ("accounts_user",)]
        with mock.patch.object(rls, "connections", {"default": connection}):
            rls.enable_rls()
        statements = [call.args[0] for call in cursor.execute.call_args_list[1:]]
        self.assertEqual(statements, [
            'ALTER TABLE public."core_unit" ENABLE ROW LEVEL SECURITY',
            'ALTER TABLE public."accounts_user" ENABLE ROW LEVEL SECURITY',
        ])
