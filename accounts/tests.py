import re
from datetime import timedelta

from django.core import mail
from django.db import IntegrityError
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from .models import User

PASSWORD = "x-Test-parola-1"


def path_in_mail(message):
    return re.search(r"http://testsite\.local(\S+)", message.body).group(1)


class UserUniquenessTests(TestCase):
    def setUp(self):
        User.objects.create_user("Ayse", "Ayse@Example.com", PASSWORD)

    def test_email_is_stored_lowercase(self):
        self.assertEqual(User.objects.get(username="Ayse").email, "ayse@example.com")

    def test_username_is_unique_ignoring_case(self):
        with self.assertRaises(IntegrityError):
            User.objects.create_user("ayse", "baska@example.com", PASSWORD)

    def test_email_is_unique_ignoring_case(self):
        with self.assertRaises(IntegrityError):
            User.objects.create_user("baska", "AYSE@example.com", PASSWORD)


@override_settings(SITE_URL="http://testsite.local", EMAIL_VERIFICATION=True)
class SignupTests(TestCase):
    def signup(self, username="deniz", email="deniz@example.com", password=PASSWORD):
        return self.client.post(
            reverse("signup"), {"username": username, "email": email, "password": password}
        )

    def login(self, identifier, password=PASSWORD):
        return self.client.post(reverse("login"), {"username": identifier, "password": password})

    def test_login_needs_verification_then_works(self):
        self.assertRedirects(self.signup(), reverse("signup_done"))
        self.assertContains(self.login("deniz@example.com"), "henüz doğrulanmamış")

        link = path_in_mail(mail.outbox[0])
        self.assertEqual(self.client.get(link).status_code, 200)
        self.assertFalse(User.objects.get().email_verified)  # GET tek başına doğrulamaz
        self.assertRedirects(self.client.post(link), reverse("login"))
        self.assertEqual(self.client.get(link).status_code, 400)  # tek kullanımlık
        self.assertRedirects(self.login("DENIZ"), reverse("dashboard"))

    def test_existing_email_is_not_revealed(self):
        self.signup()
        mail.outbox.clear()
        self.assertRedirects(self.signup(username="baska"), reverse("signup_done"))
        self.assertEqual(User.objects.count(), 1)
        self.assertIn("zaten bir hesabın var", mail.outbox[0].body)

    def test_rejects_bad_username_and_weak_password(self):
        self.assertContains(self.signup(username="a@b"), "yalnızca İngilizce harf")
        self.assertEqual(self.signup(password="12345678").status_code, 200)
        self.assertFalse(User.objects.exists())

    def test_signup_is_rate_limited(self):
        for number in range(5):
            self.signup(username=f"kisi{number}", email=f"k{number}@example.com")
        response = self.signup(username="altinci", email="altinci@example.com")
        self.assertContains(response, "Çok fazla istek")
        self.assertFalse(User.objects.filter(username="altinci").exists())

    def test_stale_unverified_signup_is_purged(self):
        self.signup()
        User.objects.update(date_joined=timezone.now() - timedelta(days=4))
        self.signup(email="yeni@example.com")
        self.assertEqual(User.objects.get().email, "yeni@example.com")


@override_settings(EMAIL_VERIFICATION=False)
class SignupWithoutVerificationTests(TestCase):
    def signup(self, username="deniz", email="deniz@example.com"):
        return self.client.post(
            reverse("signup"), {"username": username, "email": email, "password": PASSWORD}
        )

    def test_signup_logs_in_without_mail(self):
        self.assertRedirects(self.signup(), reverse("dashboard"))
        self.assertIn("_auth_user_id", self.client.session)
        self.assertEqual(mail.outbox, [])
        self.client.logout()
        login = self.client.post(reverse("login"), {"username": "deniz", "password": PASSWORD})
        self.assertRedirects(login, reverse("dashboard"))

    def test_existing_email_is_refused_on_screen(self):
        self.signup()
        self.client.logout()
        self.assertContains(self.signup(username="baska"), "hesap zaten var")
        self.assertEqual(User.objects.count(), 1)
        self.assertNotIn("_auth_user_id", self.client.session)


class LoginLockTests(TestCase):
    def setUp(self):
        User.objects.create_user("deniz", "deniz@example.com", PASSWORD, email_verified=True)

    def login(self, identifier, password, **extra):
        return self.client.post(
            reverse("login"), {"username": identifier, "password": password}, **extra
        )

    def test_locks_after_five_failures_even_with_right_password(self):
        for identifier in ["deniz", "deniz@example.com"] * 2 + ["deniz"]:
            self.assertContains(self.login(identifier, "yanlis"), "hatalı")
        self.assertContains(self.login("deniz", PASSWORD), "Çok fazla deneme")

    def test_other_address_is_not_locked_out(self):
        for _ in range(6):
            self.login("deniz", "yanlis")
        response = self.login("deniz", PASSWORD, REMOTE_ADDR="10.0.0.9")
        self.assertRedirects(response, reverse("dashboard"))

    def test_spoofed_forwarded_header_is_ignored(self):
        for number in range(6):
            response = self.login("deniz", "yanlis", HTTP_X_FORWARDED_FOR=f"1.2.3.{number}")
        self.assertContains(response, "Çok fazla deneme")

    def test_admin_login_is_locked_too(self):
        User.objects.create_superuser("yonetici", "y@example.com", PASSWORD)
        url = reverse("admin:login")
        for _ in range(5):
            self.client.post(url, {"username": "yonetici", "password": "yanlis"})
        self.client.post(url, {"username": "yonetici", "password": PASSWORD})
        self.assertNotIn("_auth_user_id", self.client.session)


@override_settings(SITE_URL="http://testsite.local")
class PasswordResetTests(TestCase):
    def setUp(self):
        User.objects.create_user("deniz", "deniz@example.com", PASSWORD)

    def request_reset(self, **extra):
        return self.client.post(reverse("password_reset"), {"email": "deniz@example.com"}, **extra)

    def test_link_ignores_host_header_and_resets(self):
        self.request_reset(HTTP_HOST="127.0.0.1")
        link = path_in_mail(mail.outbox[0])
        confirm = self.client.get(link, follow=True).redirect_chain[-1][0]
        new = "yeni-Parola-42x"
        self.client.post(confirm, {"new_password1": new, "new_password2": new})
        user = User.objects.get()
        self.assertTrue(user.check_password(new))
        self.assertTrue(user.email_verified)

    def test_reset_is_rate_limited(self):
        for _ in range(4):
            response = self.request_reset()
        self.assertContains(response, "Çok fazla istek")
        self.assertEqual(len(mail.outbox), 3)
