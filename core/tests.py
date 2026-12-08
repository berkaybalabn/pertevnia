from django.db import IntegrityError
from django.test import TestCase
from django.urls import reverse

from accounts.models import User

from .models import PointEvent


class DashboardTests(TestCase):
    def test_visitor_sees_signup(self):
        self.assertContains(self.client.get(reverse("dashboard")), reverse("signup"))

    def test_member_sees_points(self):
        user = User.objects.create_user("deniz", "d@example.com", "x-Test-parola-1")
        PointEvent.objects.create(user=user, points=137, reason="unit", reference="1")
        self.client.force_login(user)
        self.assertContains(self.client.get(reverse("dashboard")), "137")


class PointEventTests(TestCase):
    def test_same_unit_cannot_score_twice(self):
        user = User.objects.create_user("deniz", "d@example.com", "x-Test-parola-1")
        PointEvent.objects.create(user=user, points=100, reason="unit", reference="1")
        with self.assertRaises(IntegrityError):
            PointEvent.objects.create(user=user, points=100, reason="unit", reference="1")
