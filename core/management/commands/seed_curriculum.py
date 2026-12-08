import random
import re

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from core.curriculum import de, en
from core.models import Question, ReadingPassage, Unit, VocabularyItem

CONTENT = {"en": en, "de": de}
STORY_REF = re.compile(r"\[\[(?:[^\]|]*\|)?([^\]|]+)\]\]")


def shuffled(options, seed):
    """Aynı soru her yüklemede aynı sırayı alır."""
    result = list(options)
    random.Random(seed).shuffle(result)
    return result


def check_unit(language, data):
    name = f"{language} {data['level']} “{data['title']}”"
    headwords = [item["word"] for item in data["words"]]
    referenced = set(STORY_REF.findall(data["story"]))
    if not 8 <= len(headwords) <= 10:
        raise CommandError(f"{name}: kelime sayısı 8–10 olmalı ({len(headwords)}).")
    if referenced != set(headwords):
        raise CommandError(f"{name}: hikâye ile kelime listesi uyuşmuyor: {referenced ^ set(headwords)}")
    for item in data["words"]:
        if len(item["examples"]) < 2:
            raise CommandError(f"{name}: “{item['word']}” için en az 2 örnek gerekli.")
        if language == "de" and item["part_of_speech"].startswith("Substantiv"):
            if not {"article", "plural"} <= item["german_meta"].keys():
                raise CommandError(f"{name}: “{item['word']}” için artikel ve çoğul gerekli.")


class Command(BaseCommand):
    help = "Başlangıç müfredatını yükler. Tekrar çalıştırmak güvenlidir; ilerlemeyi silmez."

    @transaction.atomic
    def handle(self, *args, **options):
        for language, module in CONTENT.items():
            for data in module.UNITS:
                check_unit(language, data)
                self._load_unit(language, data)
            for level, questions in module.PLACEMENT.items():
                for question in questions:
                    self._load_question(language, level, None, question)
        self.stdout.write(
            self.style.SUCCESS(
                f"Hazır: {Unit.objects.count()} ünite, {VocabularyItem.objects.count()} kelime, "
                f"{Question.objects.count()} soru, {ReadingPassage.objects.count()} okuma parçası."
            )
        )

    def _load_unit(self, language, data):
        level = data["level"]
        unit, _ = Unit.objects.update_or_create(
            language=language,
            level=level,
            order=data.get("order", 1),
            defaults={
                "title": data["title"],
                "theme_tag": data["theme_tag"],
                "story_content": data["story"].strip(),
                "grammar_notes": data["grammar"],
                # Seviyede tek ünite olduğu için aynı zamanda seviye sonu bloğudur.
                "is_checkpoint": True,
            },
        )
        for item in data["words"]:
            fields = {key: value for key, value in item.items() if key != "word"}
            VocabularyItem.objects.update_or_create(
                unit=unit,
                word=item["word"],
                defaults={**fields, "language": language, "cefr_level": level},
            )
        for question in data["questions"]:
            self._load_question(language, level, unit, question)
        passage = data["reading"]
        ReadingPassage.objects.update_or_create(
            language=language,
            level=level,
            title=passage["title"],
            defaults={
                "unit": unit,
                "content": passage["content"].strip(),
                "estimated_minutes": passage["minutes"],
                "comprehension_questions": [
                    {
                        "prompt": q["prompt_text"],
                        "options": shuffled(q["options"], q["prompt_text"]),
                        "answer": q["correct_answer"],
                        "explanation": q["explanation"],
                    }
                    for q in passage["questions"]
                ],
            },
        )

    def _load_question(self, language, level, unit, data):
        defaults = {**data, "options": shuffled(data["options"], data["prompt_text"] + data["audio_script"])}
        Question.objects.update_or_create(
            language=language,
            level=level,
            unit=unit,
            prompt_text=data["prompt_text"],
            audio_script=data["audio_script"],
            defaults=defaults,
        )
