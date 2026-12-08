from django.contrib import admin

from . import models


@admin.register(models.Unit)
class UnitAdmin(admin.ModelAdmin):
    list_display = ("title", "language", "level", "order", "is_checkpoint")
    list_filter = ("language", "level")


@admin.register(models.VocabularyItem)
class VocabularyItemAdmin(admin.ModelAdmin):
    list_display = ("word", "language", "cefr_level", "unit")
    list_filter = ("language", "cefr_level")
    search_fields = ("word", "translation_tr")


@admin.register(models.Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ("__str__", "skill_type", "unit")
    list_filter = ("language", "level", "skill_type")


@admin.register(models.ReadingPassage)
class ReadingPassageAdmin(admin.ModelAdmin):
    list_display = ("title", "language", "level", "unit")
    list_filter = ("language", "level")


admin.site.register(
    [
        models.LanguageProfile,
        models.UserVocabProgress,
        models.UserUnitProgress,
        models.SpeakingSession,
        models.PointEvent,
        models.ExamAttempt,
    ]
)
