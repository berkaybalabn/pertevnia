from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

urlpatterns = [
    path("kayit/", views.signup, name="signup"),
    path("kayit/tamam/", views.signup_done, name="signup_done"),
    path("dogrula/<uidb64>/<token>/", views.verify_email, name="verify_email"),
    path("dogrulama-gonder/", views.resend_verification, name="resend_verification"),
    path("giris/", views.LoginView.as_view(), name="login"),
    path("cikis/", auth_views.LogoutView.as_view(), name="logout"),
    path("parola-sifirla/", views.PasswordResetView.as_view(), name="password_reset"),
    path(
        "parola-sifirla/gonderildi/",
        auth_views.PasswordResetDoneView.as_view(template_name="accounts/password_reset_done.html"),
        name="password_reset_done",
    ),
    path(
        "parola-sifirla/<uidb64>/<token>/",
        views.PasswordResetConfirmView.as_view(),
        name="password_reset_confirm",
    ),
]
