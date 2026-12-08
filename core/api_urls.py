from django.urls import path

from . import api

urlpatterns = [
    path("overview/", api.overview, name="api_overview"),
    path("placement/start/", api.placement_start, name="api_placement_start"),
    path("placement/<int:attempt_id>/answer/", api.placement_answer, name="api_placement_answer"),
    path("units/<int:unit_id>/", api.unit_detail, name="api_unit"),
    path("units/<int:unit_id>/story-read/", api.unit_story_read, name="api_unit_story_read"),
    path("units/<int:unit_id>/exam/", api.unit_exam, name="api_unit_exam"),
    path("units/<int:unit_id>/speaking/", api.unit_speaking, name="api_unit_speaking"),
    path("checkpoint/start/", api.checkpoint_start, name="api_checkpoint_start"),
    path("checkpoint/<int:attempt_id>/submit/", api.checkpoint_submit, name="api_checkpoint_submit"),
    path("vocab/", api.vocab_list, name="api_vocab"),
    path("vocab/review/", api.vocab_review_queue, name="api_vocab_review"),
    path("vocab/<int:vocab_id>/rate/", api.vocab_rate, name="api_vocab_rate"),
    path("vocab/<int:vocab_id>/type/", api.vocab_type, name="api_vocab_type"),
    path("vocab/<int:vocab_id>/add/", api.vocab_add, name="api_vocab_add"),
    path("readings/", api.reading_list, name="api_readings"),
    path("readings/<int:passage_id>/", api.reading_detail, name="api_reading"),
    path("readings/<int:passage_id>/submit/", api.reading_submit, name="api_reading_submit"),
    path("readings/<int:passage_id>/lookup/", api.reading_lookup, name="api_reading_lookup"),
    path("speaking/", api.speaking_options, name="api_speaking"),
    path("speaking/coach/", api.speaking_coach, name="api_speaking_coach"),
    path("speaking/dialogue/", api.speaking_dialogue, name="api_speaking_dialogue"),
    path("leaderboard/", api.leaderboard, name="api_leaderboard"),
]
