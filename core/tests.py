from django.test import TestCase
from django.urls import reverse


class DashboardTests(TestCase):
    def test_dashboard_renders(self):
        response = self.client.get(reverse("dashboard"))
        self.assertContains(response, "Pertevnia")
