from django.urls import path

from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("dil/<str:code>/", views.set_language, name="set_language"),
    path("uniteler/", views.page("units.html"), name="units"),
    path("uniteler/<int:unit_id>/", views.unit_detail, name="unit"),
    path("seviye-testi/", views.page("placement_test.html"), name="placement"),
    path("kelimeler/", views.page("vocabulary_hub.html"), name="vocabulary"),
    path("konusma/", views.page("speaking_lab.html"), name="speaking"),
    path("liderlik/", views.page("leaderboard.html"), name="leaderboard"),
]
