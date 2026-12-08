import logging

from django.conf import settings
from django.contrib.auth.tokens import PasswordResetTokenGenerator
from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.urls import reverse
from django.utils.encoding import force_bytes
from django.utils.http import urlsafe_base64_encode

logger = logging.getLogger(__name__)


class VerificationTokenGenerator(PasswordResetTokenGenerator):
    key_salt = "accounts.verify-email"

    def _make_hash_value(self, user, timestamp):
        # Doğrulanınca veya adres değişince eski bağlantı geçersiz olur.
        return f"{user.pk}{user.email}{user.email_verified}{timestamp}"


verification_token = VerificationTokenGenerator()


def absolute_url(path):
    # İsteğin Host başlığı kullanılmaz: sahte bir Host ile bağlantı başka siteye yönlendirilebilir.
    return settings.SITE_URL.rstrip("/") + path


def _send(template, subject, to, context):
    try:
        send_mail(subject, render_to_string(template, context), None, [to])
    except Exception:
        logger.exception("E-posta gönderilemedi")


def send_verification(user):
    path = reverse(
        "verify_email",
        args=[urlsafe_base64_encode(force_bytes(user.pk)), verification_token.make_token(user)],
    )
    _send(
        "accounts/email/verify.txt",
        "Pertevnia: e-postanı doğrula",
        user.email,
        {"username": user.username, "link": absolute_url(path)},
    )


def send_already_registered(email):
    _send(
        "accounts/email/already_registered.txt",
        "Pertevnia: bu adresle zaten bir hesap var",
        email,
        {"link": absolute_url(reverse("password_reset"))},
    )
