import json
import math
from datetime import timedelta
from io import StringIO
from unittest import mock

from django.core.management import call_command
from django.test import Client, TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from accounts.models import User

from .models import (
    ExamAttempt,
    Question,
    SpeakingSession,
    Unit,
    UserVocabProgress,
    VocabularyItem,
)
from .services import adaptive_test, ai_coach
from .services import progress as rules
from .services.text import matches

LONG_ANSWER = (
    "I get up at seven then I make some tea and eat bread before I walk to the bus stop "
    "with my friendly neighbour because work starts early and I never want to be late, "
    "although some days the traffic is terrible and everyone arrives after nine"
)


class ApiTestCase(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_curriculum", stdout=StringIO())
        cls.user = User.objects.create_user("deniz", "d@example.com", "x-Test-parola-1", email_verified=True)
        cls.a1 = Unit.objects.get(language="en", level="A1", order=1)
        cls.a2 = Unit.objects.get(language="en", level="A1", order=2)  # sıradaki ünite

    def setUp(self):
        self.client.force_login(self.user)

    def get(self, name, *args, **query):
        return self.client.get(reverse(name, args=args), query)

    def post(self, name, *args, **data):
        return self.client.post(reverse(name, args=args), json.dumps(data), content_type="application/json")

    def right_answers(self, questions):
        return {str(q.pk): q.correct_answer.split(" | ")[0] for q in questions}

    def points(self):
        return sum(self.user.point_events.values_list("points", flat=True))


class AccessTests(ApiTestCase):
    def test_login_is_required(self):
        response = Client().get(reverse("api_overview"), {"language": "en"})
        self.assertEqual(response.status_code, 401)

    def test_post_needs_csrf_token(self):
        client = Client(enforce_csrf_checks=True)
        client.force_login(self.user)
        response = client.post(reverse("api_placement_start"), "{}", content_type="application/json")
        self.assertEqual(response.status_code, 403)

    def test_locked_unit_is_refused(self):
        self.assertEqual(self.get("api_unit", self.a2.pk).status_code, 403)
        self.assertEqual(self.post("api_unit_exam", self.a2.pk, answers={}).status_code, 403)

    def test_correct_answers_are_not_sent_in_advance(self):
        data = self.get("api_unit", self.a1.pk).json()
        for question in data["exam"]:
            self.assertEqual(set(question), {"id", "skill", "prompt", "audio", "options"})


class UnitFlowTests(ApiTestCase):
    def test_needs_both_exam_and_speaking(self):
        answers = self.right_answers(self.a1.questions.all())
        first = self.post("api_unit_exam", self.a1.pk, answers=answers).json()
        self.assertEqual(first["score"], 100)
        self.assertFalse(first["progress"]["completed"])

        second = self.post("api_unit_speaking", self.a1.pk, text=LONG_ANSWER).json()
        self.assertTrue(second["progress"]["completed"])
        self.assertEqual(second["points"], 110)  # konuşma 10 + ünite 100
        self.assertTrue(rules.is_unlocked(self.user, self.a2))
        # Seviye yalnızca seviyedeki son ünite bitince yükselir.
        self.assertEqual(rules.get_profile(self.user, "en").current_level, "A1")

        self.post("api_unit_exam", self.a1.pk, answers=answers)
        self.assertEqual(self.points(), 110)  # ikinci kez ünite puanı yok

    def test_pass_mark_is_eighty(self):
        questions = list(self.a1.questions.exclude(skill_type="speaking_prompt"))
        needed = math.ceil(len(questions) * 0.8)
        below = self.post("api_unit_exam", self.a1.pk, answers=self.right_answers(questions[:needed - 1])).json()
        self.assertLess(below["score"], 80)
        passed = self.post("api_unit_exam", self.a1.pk, answers=self.right_answers(questions[:needed])).json()
        self.assertGreaterEqual(passed["score"], 80)
        worse = self.post("api_unit_exam", self.a1.pk, answers={}).json()
        self.assertEqual((worse["score"], worse["progress"]["exam_score"]), (0, passed["score"]))

    def test_lessons_are_recorded_without_points(self):
        for lesson in ("story", "words", "grammar"):
            self.assertEqual(self.post("api_unit_lesson", self.a1.pk, lesson=lesson).status_code, 200)
        progress = self.get("api_unit", self.a1.pk).json()["progress"]
        self.assertTrue(progress["story_read"] and progress["words_done"] and progress["grammar_done"])
        self.assertEqual(self.points(), 0)
        self.assertEqual(self.post("api_unit_lesson", self.a1.pk, lesson="exam").status_code, 400)

    def test_single_answer_is_checked_on_the_server(self):
        question = self.a1.questions.exclude(options=[]).first()
        right = self.post("api_unit_answer", self.a1.pk, question=question.pk, answer=question.correct_answer).json()
        wrong = self.post("api_unit_answer", self.a1.pk, question=question.pk, answer="yanlış").json()
        self.assertEqual((right["correct"], wrong["correct"]), (True, False))
        self.assertEqual(wrong["answer"], question.correct_answer)

    def test_grammar_practice_is_sent_with_the_unit(self):
        # Henüz yenilenmeyen ünitelerde (eski biçim) her notun çoktan seçmeli alıştırması var.
        for unit in Unit.objects.all():
            for note in unit.grammar_notes:
                if "kind" not in note:
                    self.assertTrue(note["practice"] and note["practice"][0]["answer"] in note["practice"][0]["options"], unit)
        # Yeni standart: diyalog, kurallar, IPA'lı örnekler, cevap anahtarlı alıştırmalar.
        blocks = self.get("api_unit", self.a1.pk).json()["grammar"]
        self.assertEqual([blocks[0]["kind"], blocks[-2]["kind"], blocks[-1]["kind"]], ["dialogue", "examples", "exercises"])
        self.assertTrue(all(item["answers"] for item in blocks[-1]["items"]))

    def test_short_or_repeated_speaking_is_rejected(self):
        self.assertEqual(self.post("api_unit_speaking", self.a1.pk, text="Hello there").status_code, 400)
        self.assertEqual(self.post("api_unit_speaking", self.a1.pk, text="go " * 30).status_code, 400)

    def test_speaking_points_are_capped_per_day(self):
        for _ in range(7):
            self.post("api_unit_speaking", self.a1.pk, text=LONG_ANSWER)
        self.assertEqual(self.points(), 50)

    def test_typed_answers_ignore_case_and_punctuation(self):
        self.assertTrue(matches("she usually gets up at seven", "She usually gets up at seven."))
        self.assertTrue(matches("He didn’t catch the train", "He didn't catch the train. | He did not catch the train."))
        self.assertFalse(matches("", "x"))
        # Yabancı aksan, kısaltma ve 's farkı sayılmaz; Almanca ü/ö/ä farkı sayılır.
        self.assertTrue(matches("Lucia is not British", "Lucía isn't British."))
        self.assertTrue(matches("Lucia isnt British", "Lucía isn't British."))
        self.assertTrue(matches("What is your name", "What's your name?"))
        self.assertTrue(matches("She has got a car", "She's got a car."))
        self.assertTrue(matches("I cannot swim", "I can't swim."))
        self.assertTrue(matches("Izmir is big", "İzmir is big."))
        self.assertTrue(matches("Strasse", "Straße"))
        self.assertFalse(matches("schon", "schön"))
        self.assertFalse(matches("She is got a car", "She has got a car."))
        self.assertFalse(matches("Yes, I'm.", "Yes, I am."))
        self.assertFalse(matches("Yes, there's.", "Yes, there is."))
        self.assertTrue(matches("No, I'm not.", "No, I am not. | No, I'm not."))


class PlacementTests(ApiTestCase):
    def run_test(self, answer_for):
        data = self.post("api_placement_start", language="en").json()
        seen = []
        while not data["finished"]:
            question = Question.objects.get(pk=data["question"]["id"])
            seen.append(question)
            data = self.post(
                "api_placement_answer", data["attempt"], question=question.pk, answer=answer_for(question)
            ).json()
        return data, seen

    def test_all_correct_reaches_c1(self):
        data, seen = self.run_test(
            lambda q: LONG_ANSWER if q.skill_type == "speaking_prompt" else q.correct_answer
        )
        self.assertEqual((data["level"], data["score"], len(seen)), ("C1", 100, adaptive_test.TOTAL_STEPS))
        self.assertEqual(len({q.pk for q in seen}), len(seen))
        self.assertEqual(seen[0].level, "B1")
        skills = {q.skill_type for q in seen}
        self.assertTrue({"reading_inference", "listening_dictation", "speaking_prompt"} <= skills)
        self.assertEqual(rules.get_profile(self.user, "en").current_level, "C1")

    def test_all_wrong_gives_a1(self):
        data, _ = self.run_test(lambda q: "yanlış")
        self.assertEqual((data["level"], data["score"]), ("A1", 0))

    def test_ladder_rules(self):
        self.assertEqual(adaptive_test.next_step("B1", 0, True), ("B1", 1))
        self.assertEqual(adaptive_test.next_step("B1", 1, True), ("B2", 0))
        self.assertEqual(adaptive_test.next_step("B1", 1, False), ("A2", 0))
        self.assertEqual(adaptive_test.next_step("A1", 0, False), ("A1", 0))

    def test_question_cannot_be_answered_twice(self):
        data = self.post("api_placement_start", language="en").json()
        payload = {"question": data["question"]["id"], "answer": "x"}
        self.post("api_placement_answer", data["attempt"], **payload)
        self.assertEqual(self.post("api_placement_answer", data["attempt"], **payload).status_code, 409)

    def test_other_users_attempt_is_hidden(self):
        data = self.post("api_placement_start", language="en").json()
        other = User.objects.create_user("baska", "b@example.com", "x-Test-parola-1")
        self.client.force_login(other)
        response = self.post(
            "api_placement_answer", data["attempt"], question=data["question"]["id"], answer="x"
        )
        self.assertEqual(response.status_code, 404)


class CheckpointTests(ApiTestCase):
    def test_passing_completes_the_level(self):
        data = self.post("api_checkpoint_start", language="en").json()
        questions = Question.objects.filter(pk__in=[q["id"] for q in data["questions"]])
        result = self.post("api_checkpoint_submit", data["attempt"], answers=self.right_answers(questions)).json()
        self.assertEqual((result["passed"], result["level"], result["points"]), (True, "A2", 200))
        self.assertTrue(self.user.unit_progress.get(unit=self.a1).is_completed)
        again = self.post("api_checkpoint_submit", data["attempt"], answers={})
        self.assertEqual(again.status_code, 404)

    def test_failing_reveals_no_answers(self):
        data = self.post("api_checkpoint_start", language="en").json()
        result = self.post("api_checkpoint_submit", data["attempt"], answers={}).json()
        self.assertFalse(result["passed"])
        self.assertNotIn("answer", result["results"][0])

    def test_daily_limit(self):
        for _ in range(3):
            self.post("api_checkpoint_start", language="en")
        self.assertEqual(self.post("api_checkpoint_start", language="en").status_code, 429)
        self.assertEqual(ExamAttempt.objects.count(), 3)


class VocabTests(ApiTestCase):
    def setUp(self):
        super().setUp()
        self.word = VocabularyItem.objects.get(language="en", word="neighbour")

    def test_points_only_when_review_is_due(self):
        first = self.post("api_vocab_rate", self.word.pk, rating="known").json()
        self.assertEqual((first["mastery"], first["points"]), (1, 2))
        early = self.post("api_vocab_rate", self.word.pk, rating="known").json()
        self.assertEqual((early["mastery"], early["points"]), (1, 0))
        UserVocabProgress.objects.update(next_review_at=timezone.now() - timedelta(minutes=1))
        due = self.post("api_vocab_rate", self.word.pk, rating="known").json()
        self.assertEqual((due["mastery"], due["points"]), (2, 2))

    def test_typed_test_is_checked_on_server(self):
        self.assertTrue(self.post("api_vocab_type", self.word.pk, answer="Neighbour").json()["correct"])
        wrong = self.post("api_vocab_type", self.word.pk, answer="neighbor hood").json()
        self.assertEqual((wrong["correct"], wrong["mastery"]), (False, 0))

    def test_list_filters(self):
        words = self.get("api_vocab", language="de", level="B1", q="kira").json()["words"]
        self.assertIn("Miete", [w["word"] for w in words])
        self.assertTrue(all(w["level"] == "B1" for w in words))

    def test_review_queue_only_offers_open_units(self):
        cards = self.get("api_vocab_review", language="en").json()["cards"]
        self.assertEqual({c["unit"] for c in cards}, {self.a1.pk})


def gemini_response(payload):
    response = mock.Mock()
    response.json.return_value = {"candidates": [{"content": {"parts": [{"text": json.dumps(payload)}]}}]}
    return response


@override_settings(AI_API_KEY="test-anahtari", AI_PROVIDER="gemini")
class AiTests(ApiTestCase):
    def prompt(self):
        return Question.objects.filter(language="en", level="A1", skill_type="speaking_prompt").first()

    def test_coach_output_is_filtered(self):
        payload = {"natural_version": "I went.", "corrections": ["bozuk", {"original": "go", "corrected": "went"}],
                   "extra": "<script>"}
        with mock.patch.object(ai_coach.requests, "post", return_value=gemini_response(payload)) as post:
            data = self.post("api_speaking_coach", prompt=self.prompt().pk, text=LONG_ANSWER).json()
        self.assertEqual(data["feedback"]["corrections"],
                         [{"original": "go", "corrected": "went", "explanation_tr": ""}])
        self.assertNotIn("extra", data["feedback"])
        self.assertNotIn("test-anahtari", post.call_args.args[0])  # anahtar URL'ye yazılmaz

    def test_daily_quota(self):
        with mock.patch.object(ai_coach, "USER_DAILY_LIMIT", 2), \
             mock.patch.object(ai_coach.requests, "post", return_value=gemini_response({})) as post:
            codes = [self.post("api_speaking_coach", prompt=self.prompt().pk, text="hi").status_code
                     for _ in range(3)]
        self.assertEqual(codes, [200, 200, 429])
        self.assertEqual(post.call_count, 2)

    def test_dialogue_keeps_history(self):
        reply = gemini_response({"reply": "What would you like?", "tip": None})
        with mock.patch.object(ai_coach.requests, "post", return_value=reply) as post:
            first = self.post("api_speaking_dialogue", language="en", scenario="cafe", text="Hello").json()
            self.post("api_speaking_dialogue", session=first["session"], text="A tea please")
        self.assertEqual(len(post.call_args.kwargs["json"]["contents"]), 3)
        self.assertEqual(len(SpeakingSession.objects.get().transcript), 4)

    @override_settings(AI_API_KEY="")
    def test_without_key_unit_speaking_still_completes(self):
        data = self.post("api_unit_speaking", self.a1.pk, text=LONG_ANSWER).json()
        self.assertTrue(data["progress"]["speaking_completed"])
        self.assertIn("yapılandırılmamış", data["notice"])


class LeaderboardTests(ApiTestCase):
    def test_shows_only_names_and_points(self):
        rules.award(self.user, "reading", "1")
        data = self.get("api_leaderboard").json()
        self.assertEqual(data["week"]["me"], {"rank": 1, "username": "deniz", "points": 20, "me": True})
        self.assertNotIn("d@example.com", json.dumps(data))

    def test_streak_resets_after_a_gap(self):
        profile = rules.record_study(self.user, "en")
        profile.last_studied_date = timezone.localdate() - timedelta(days=1)
        profile.save()
        self.assertEqual(rules.record_study(self.user, "en").streak_count, 2)
        profile.refresh_from_db()
        profile.last_studied_date = timezone.localdate() - timedelta(days=3)
        self.assertEqual(rules.current_streak(profile), 0)


@override_settings(AI_PROVIDER="gemini", AI_API_KEY="test-key")
class AIRetryTests(TestCase):
    def test_busy_model_is_retried_once(self):
        user = User.objects.create_user("retry_user", "retry@example.com")
        busy = mock.Mock(status_code=503)
        ok = mock.Mock(status_code=200)
        ok.json.return_value = {"candidates": [{"content": {"parts": [{"text": '{"ok": true}'}]}}]}
        with mock.patch.object(ai_coach.requests, "post", side_effect=[busy, ok]) as post, \
                mock.patch.object(ai_coach.time, "sleep"):
            self.assertEqual(ai_coach._generate(user, "system", []), {"ok": True})
        self.assertEqual(post.call_count, 2)
