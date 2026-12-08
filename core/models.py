from django.conf import settings
from django.core.validators import MaxValueValidator
from django.db import models
from django.db.models.functions import Lower
from django.utils import timezone


class Language(models.TextChoices):
    EN = "en", "İngilizce"
    DE = "de", "Almanca"


class Level(models.TextChoices):
    A1 = "A1", "A1"
    A2 = "A2", "A2"
    B1 = "B1", "B1"
    B2 = "B2", "B2"
    C1 = "C1", "C1"


def language_field():
    return models.CharField("dil", max_length=2, choices=Language.choices)


def level_field(verbose_name="seviye", **kwargs):
    return models.CharField(verbose_name, max_length=2, choices=Level.choices, **kwargs)


class LanguageProfile(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="language_profiles"
    )
    language = language_field()
    current_level = level_field("güncel seviye", default=Level.A1)
    estimated_exam_score = models.CharField(max_length=50, null=True, blank=True)
    daily_goal_minutes = models.PositiveIntegerField(default=15)
    streak_count = models.PositiveIntegerField(default=0)
    last_studied_date = models.DateField(null=True, blank=True)

    class Meta:
        verbose_name = "dil profili"
        verbose_name_plural = "dil profilleri"
        constraints = [
            models.UniqueConstraint(fields=["user", "language"], name="profile_user_language_unique"),
        ]

    def __str__(self):
        return f"{self.user} · {self.language.upper()} {self.current_level}"


class Unit(models.Model):
    language = language_field()
    level = level_field()
    order = models.PositiveIntegerField("sıra")
    title = models.CharField("başlık", max_length=200)
    theme_tag = models.CharField(max_length=60, blank=True)
    story_content = models.TextField("hikâye")
    grammar_notes = models.JSONField("dilbilgisi notları", default=list, blank=True)
    is_checkpoint = models.BooleanField(default=False)

    class Meta:
        verbose_name = "ünite"
        verbose_name_plural = "üniteler"
        ordering = ["language", "level", "order"]
        constraints = [
            models.UniqueConstraint(
                fields=["language", "level", "order"], name="unit_language_level_order_unique"
            ),
        ]

    def __str__(self):
        return f"{self.language.upper()} {self.level}.{self.order} {self.title}"


class VocabularyItem(models.Model):
    # Okuma sırasında AI'dan gelen kelimelerin ünitesi yoktur.
    unit = models.ForeignKey(
        Unit, on_delete=models.SET_NULL, null=True, blank=True, related_name="vocabularies"
    )
    language = language_field()
    word = models.CharField("kelime", max_length=120)
    ipa = models.CharField("IPA", max_length=160, blank=True)
    part_of_speech = models.CharField("tür", max_length=60, blank=True)
    german_meta = models.JSONField(default=dict, blank=True)
    cefr_level = level_field("CEFR seviyesi")
    definition_target = models.TextField("hedef dilde tanım")
    translation_tr = models.CharField("Türkçe karşılık", max_length=200)
    examples = models.JSONField("örnekler", default=list, blank=True)
    collocations = models.JSONField("eşdizimlilikler", default=list, blank=True)
    usage_note = models.TextField("kullanım notu", blank=True)

    class Meta:
        verbose_name = "kelime"
        verbose_name_plural = "kelimeler"
        ordering = ["language", Lower("word")]
        constraints = [
            models.UniqueConstraint(
                "language",
                Lower("word"),
                condition=models.Q(unit__isnull=True),
                name="vocab_free_word_unique",
            ),
        ]

    def __str__(self):
        return f"{self.word} ({self.language})"


class UserVocabProgress(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="vocab_progress"
    )
    vocab = models.ForeignKey(VocabularyItem, on_delete=models.CASCADE, related_name="progress")
    mastery_level = models.PositiveSmallIntegerField(default=0, validators=[MaxValueValidator(3)])
    correct_count = models.PositiveIntegerField(default=0)
    wrong_count = models.PositiveIntegerField(default=0)
    next_review_at = models.DateTimeField(default=timezone.now, db_index=True)

    class Meta:
        verbose_name = "kelime ilerlemesi"
        verbose_name_plural = "kelime ilerlemeleri"
        constraints = [
            models.UniqueConstraint(fields=["user", "vocab"], name="vocabprogress_user_vocab_unique"),
        ]


class Question(models.Model):
    class Skill(models.TextChoices):
        VOCAB = "vocab", "Kelime"
        GRAMMAR = "grammar", "Dilbilgisi"
        LISTENING_DICTATION = "listening_dictation", "Dinleme / yazma"
        READING_INFERENCE = "reading_inference", "Okuma çıkarımı"
        SPEAKING_PROMPT = "speaking_prompt", "Konuşma"
        EXAM_IELTS_READING = "exam_ielts_reading", "IELTS okuma (v2)"

    unit = models.ForeignKey(
        Unit, on_delete=models.CASCADE, null=True, blank=True, related_name="questions"
    )
    language = language_field()
    level = level_field()
    skill_type = models.CharField(max_length=32, choices=Skill.choices)
    prompt_text = models.TextField("soru")
    audio_script = models.TextField("seslendirilecek metin", blank=True)
    options = models.JSONField("şıklar", default=list, blank=True)
    correct_answer = models.TextField("doğru cevap / değerlendirme ölçütü")
    explanation = models.TextField("açıklama", blank=True)

    class Meta:
        verbose_name = "soru"
        verbose_name_plural = "sorular"

    def __str__(self):
        return f"{self.language.upper()} {self.level} · {self.prompt_text[:60]}"


class ReadingPassage(models.Model):
    language = language_field()
    level = level_field()
    unit = models.ForeignKey(
        Unit, on_delete=models.SET_NULL, null=True, blank=True, related_name="passages"
    )
    title = models.CharField("başlık", max_length=200)
    content = models.TextField("metin")
    estimated_minutes = models.PositiveIntegerField(default=3)
    comprehension_questions = models.JSONField("anlama soruları", default=list, blank=True)

    class Meta:
        verbose_name = "okuma parçası"
        verbose_name_plural = "okuma parçaları"
        ordering = ["language", "level", "title"]

    def __str__(self):
        return f"{self.language.upper()} {self.level} · {self.title}"


class UserUnitProgress(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="unit_progress"
    )
    unit = models.ForeignKey(Unit, on_delete=models.CASCADE, related_name="progress")
    story_read = models.BooleanField(default=False)
    words_done = models.BooleanField(default=False)
    grammar_done = models.BooleanField(default=False)
    exam_score = models.PositiveSmallIntegerField(default=0, validators=[MaxValueValidator(100)])
    speaking_completed = models.BooleanField(default=False)
    is_completed = models.BooleanField(default=False)

    class Meta:
        verbose_name = "ünite ilerlemesi"
        verbose_name_plural = "ünite ilerlemeleri"
        constraints = [
            models.UniqueConstraint(fields=["user", "unit"], name="unitprogress_user_unit_unique"),
        ]


class SpeakingSession(models.Model):
    class Mode(models.TextChoices):
        COACH = "coach", "Senaryo koçu"
        DIALOGUE = "dialogue", "Diyalog"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="speaking_sessions"
    )
    language = language_field()
    level = level_field()
    mode = models.CharField(max_length=10, choices=Mode.choices)
    topic = models.CharField("konu", max_length=200)
    transcript = models.JSONField(default=list, blank=True)
    ai_feedback = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "konuşma oturumu"
        verbose_name_plural = "konuşma oturumları"
        ordering = ["-created_at"]


class PointEvent(models.Model):
    class Reason(models.TextChoices):
        UNIT = "unit", "Ünite tamamlama"
        CHECKPOINT = "checkpoint", "Checkpoint sınavı"
        VOCAB_REVIEW = "vocab_review", "Kelime tekrarı"
        READING = "reading", "Okuma"
        SPEAKING = "speaking", "Speaking"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="point_events"
    )
    points = models.PositiveIntegerField("puan")
    reason = models.CharField("sebep", max_length=20, choices=Reason.choices)
    # Aynı iş için ikinci kez puan verilmesini engelleyen anahtar (ör. ünite id'si).
    reference = models.CharField(max_length=60, blank=True)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)

    class Meta:
        verbose_name = "puan kaydı"
        verbose_name_plural = "puan kayıtları"
        constraints = [
            models.UniqueConstraint(
                fields=["user", "reason", "reference"],
                condition=~models.Q(reference=""),
                name="pointevent_once_per_reference",
            ),
        ]


class ExamAttempt(models.Model):
    """Seviye testi ve checkpoint sınavının sunucuda tutulan durumu."""

    class Kind(models.TextChoices):
        PLACEMENT = "placement", "Seviye testi"
        CHECKPOINT = "checkpoint", "Checkpoint"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="exam_attempts"
    )
    kind = models.CharField(max_length=12, choices=Kind.choices)
    language = language_field()
    level = level_field(help_text="Checkpoint için sınanan seviye; seviye testinde güncel basamak.")
    state = models.JSONField(default=dict, blank=True)
    result_level = level_field("sonuç", blank=True)
    score = models.PositiveSmallIntegerField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    finished_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        verbose_name = "sınav denemesi"
        verbose_name_plural = "sınav denemeleri"
        ordering = ["-created_at"]


class WordForm(models.Model):
    """Okumada tıklanan biçimi sözlük başlığına bağlar; aynı kelime için AI'a tekrar gidilmez."""

    language = language_field()
    form = models.CharField(max_length=60)
    vocab = models.ForeignKey(VocabularyItem, on_delete=models.CASCADE, related_name="forms")

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["language", "form"], name="wordform_language_form_unique"),
        ]
