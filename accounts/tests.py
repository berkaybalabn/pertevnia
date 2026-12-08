from django.db import IntegrityError
from django.test import TestCase

from .models import User


class UserUniquenessTests(TestCase):
    def setUp(self):
        User.objects.create_user("Ayse", "Ayse@Example.com", "x-Test-parola-1")

    def test_email_is_stored_lowercase(self):
        self.assertEqual(User.objects.get(username="Ayse").email, "ayse@example.com")

    def test_username_is_unique_ignoring_case(self):
        with self.assertRaises(IntegrityError):
            User.objects.create_user("ayse", "baska@example.com", "x-Test-parola-1")

    def test_email_is_unique_ignoring_case(self):
        with self.assertRaises(IntegrityError):
            User.objects.create_user("baska", "AYSE@example.com", "x-Test-parola-1")
