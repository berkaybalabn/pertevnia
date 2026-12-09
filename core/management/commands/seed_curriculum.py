import random
import re

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.db.models import F

from core.curriculum import de, en  # paketler: en/a1.py, en/a2.py …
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
    if not 20 <= len(headwords) <= 30:
        raise CommandError(f"{name}: kelime sayısı 20–30 olmalı ({len(headwords)}).")
    if referenced != set(headwords):
        raise CommandError(f"{name}: hikâye ile kelime listesi uyuşmuyor: {referenced ^ set(headwords)}")
    if any("kind" in block for block in data["grammar"]):
        check_standard(name, data["grammar"])
    else:
        for note in data["grammar"]:
            if not note.get("practice"):
                raise CommandError(f"{name}: “{note['title']}” için alıştırma gerekli.")
    for item in data["words"]:
        if len(item["examples"]) < 2:
            raise CommandError(f"{name}: “{item['word']}” için en az 2 örnek gerekli.")
        if language == "de" and item["part_of_speech"].startswith("Substantiv"):
            if not {"article", "plural"} <= item["german_meta"].keys():
                raise CommandError(f"{name}: “{item['word']}” için artikel ve çoğul gerekli.")


def check_standard(name, blocks):
    """Yeni dilbilgisi biçimi: diyalog, kural, IPA'lı örnekler ve cevap anahtarlı alıştırmalar."""
    kinds = [block.get("kind") for block in blocks]
    if kinds[0] != "dialogue" or "rule" not in kinds or kinds[-2:] != ["examples", "exercises"]:
        raise CommandError(f"{name}: sıra diyalog, kural(lar), örnekler, alıştırmalar olmalı.")
    samples, tasks = blocks[-2]["items"], blocks[-1]["items"]
    if len(samples) < 6 or not all(item["tr"].rstrip(".?!").count(" ") >= 1 for item in samples):
        raise CommandError(f"{name}: tam cümle çevirili en az 6 örnek gerekli.")
    if len(tasks) < 8 or not {"gap", "fix"} <= {task["type"] for task in tasks}:
        raise CommandError(f"{name}: boşluk doldurma ve düzeltme içeren en az 8 alıştırma gerekli.")
    if not all(task["answers"] for task in tasks):
        raise CommandError(f"{name}: her alıştırmanın cevabı olmalı.")
    for block in blocks:
        if block.get("kind") == "rule" and any(len(row) != len(block["head"]) for row in block["rows"]):
            raise CommandError(f"{name}: “{block['title']}” tablosunda sütun sayısı tutmuyor.")


class Command(BaseCommand):
    help = "Başlangıç müfredatını yükler. Tekrar çalıştırmak güvenlidir; ilerlemeyi silmez."

    @transaction.atomic
    def handle(self, *args, **options):
        for language, module in CONTENT.items():
            last, tags = {}, set()
            for data in module.UNITS:
                key = (data["level"], data["order"])
                tag = (data["level"], data["theme_tag"])
                if key in last or tag in tags:
                    raise CommandError(f"{language} {key}: aynı sıra veya theme_tag iki kez kullanılmış.")
                last[key] = True
                tags.add(tag)
            final = {level: max(o for lv, o in last if lv == level) for level, _ in last}
            # Üniteler yer değiştirebilsin diye eski sıra numaraları geçici olarak kenara alınır.
            Unit.objects.filter(language=language).update(order=F("order") + 1000)
            for data in module.UNITS:
                check_unit(language, data)
                self._load_unit(language, data, is_checkpoint=data["order"] == final[data["level"]])
            for level, questions in module.PLACEMENT.items():
                for question in questions:
                    self._load_question(language, level, None, question)
        self.stdout.write(
            self.style.SUCCESS(
                f"Hazır: {Unit.objects.count()} ünite, {VocabularyItem.objects.count()} kelime, "
                f"{Question.objects.count()} soru, {ReadingPassage.objects.count()} okuma parçası."
            )
        )

    def _load_unit(self, language, data, is_checkpoint):
        level = data["level"]
        unit, _ = Unit.objects.update_or_create(
            language=language,
            level=level,
            theme_tag=data["theme_tag"],
            defaults={
                "order": data["order"],
                "title": data["title"],
                "story_content": data["story"].strip(),
                "grammar_notes": [
                    note if "kind" in note else {**note, "practice": [
                        {**item, "options": shuffled(item["options"], item["prompt"])} for item in note["practice"]
                    ]}
                    for note in data["grammar"]
                ],
                "is_checkpoint": is_checkpoint,
            },
        )
        for item in data["words"]:
            fields = {key: value for key, value in item.items() if key != "word"}
            VocabularyItem.objects.update_or_create(
                unit=unit,
                word=item["word"],
                defaults={**fields, "language": language, "cefr_level": level},
            )
        # Müfredattan çıkarılan kelime ve soruları sil (okumadan kaydedilen kelimelerin ünitesi yoktur, etkilenmez).
        unit.vocabularies.exclude(word__in=[item["word"] for item in data["words"]]).delete()
        kept = [self._load_question(language, level, unit, question).pk for question in data["questions"]]
        Question.objects.filter(unit=unit).exclude(pk__in=kept).delete()
        passage = data.get("reading")
        if not passage:
            return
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
        question, _ = Question.objects.update_or_create(
            language=language,
            level=level,
            unit=unit,
            prompt_text=data["prompt_text"],
            audio_script=data["audio_script"],
            defaults=defaults,
        )
        return question
