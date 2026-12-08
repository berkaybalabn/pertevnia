import re
from datetime import timedelta

from django import forms
from django.conf import settings
from django.contrib.auth import password_validation
from django.contrib.auth.forms import AuthenticationForm, PasswordResetForm
from django.core.exceptions import ValidationError
from django.urls import reverse
from django.utils import timezone

from . import emails
from .models import User

USERNAME_RE = re.compile(r"^[A-Za-z0-9_]{3,20}$")
RESERVED_USERNAMES = {"admin", "administrator", "root", "pertevnia", "destek", "moderator", "system"}


def purge_stale_signups():
    """Hiç doğrulanmamış eski kayıtlar kullanıcı adını sonsuza dek tutmasın."""
    cutoff = timezone.now() - timedelta(seconds=settings.PASSWORD_RESET_TIMEOUT)
    User.objects.filter(
        email_verified=False,
        is_active=True,
        is_staff=False,
        last_login__isnull=True,
        date_joined__lt=cutoff,
    ).delete()


class SignupForm(forms.Form):
    username = forms.CharField(
        label="Kullanıcı adı",
        max_length=20,
        help_text="3–20 karakter: İngilizce harf, rakam ve alt çizgi. Liderlik tablosunda görünür.",
        widget=forms.TextInput(attrs={"autocomplete": "username", "autocapitalize": "none"}),
    )
    email = forms.EmailField(
        label="E-posta", widget=forms.EmailInput(attrs={"autocomplete": "email"})
    )
    password = forms.CharField(
        label="Parola",
        strip=False,
        help_text="En az 8 karakter; yalnızca rakam veya çok bilinen bir parola olmasın.",
        widget=forms.PasswordInput(attrs={"autocomplete": "new-password"}),
    )

    def clean_username(self):
        username = self.cleaned_data["username"]
        if not USERNAME_RE.match(username):
            raise ValidationError("3–20 karakter; yalnızca İngilizce harf, rakam ve alt çizgi.")
        if username.lower() in RESERVED_USERNAMES or User.objects.filter(username__iexact=username).exists():
            raise ValidationError("Bu kullanıcı adı alınmış.")
        return username

    def clean_email(self):
        return self.cleaned_data["email"].strip().lower()

    def clean(self):
        cleaned = super().clean()
        password = cleaned.get("password")
        if password:
            candidate = User(username=cleaned.get("username", ""), email=cleaned.get("email", ""))
            try:
                password_validation.validate_password(password, candidate)
            except ValidationError as error:
                self.add_error("password", error)
        return cleaned


class LoginForm(AuthenticationForm):
    username = forms.CharField(
        label="E-posta veya kullanıcı adı",
        max_length=254,
        widget=forms.TextInput(attrs={"autocomplete": "username", "autocapitalize": "none"}),
    )

    def get_invalid_login_error(self):
        if getattr(self.request, "login_locked", False):
            return ValidationError("Çok fazla deneme yapıldı. 15 dakika sonra tekrar dene.")
        if getattr(self.request, "unverified_email", False):
            self.show_resend = True
            return ValidationError("E-posta adresin henüz doğrulanmamış.")
        return ValidationError("E-posta/kullanıcı adı veya parola hatalı.")


class EmailOnlyForm(forms.Form):
    email = forms.EmailField(
        label="E-posta", widget=forms.EmailInput(attrs={"autocomplete": "email"})
    )


class SafePasswordResetForm(PasswordResetForm):
    """Bağlantıyı isteğin Host başlığından değil SITE_URL'den kurar."""

    def send_mail(self, subject_template_name, email_template_name, context, *args, **kwargs):
        path = reverse("password_reset_confirm", args=[context["uid"], context["token"]])
        context["link"] = emails.absolute_url(path)
        super().send_mail(subject_template_name, email_template_name, context, *args, **kwargs)
