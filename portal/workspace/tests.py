from django.test import TestCase
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from .models import Branding

class PortalTests(TestCase):
    def test_requires_login(self):
        self.assertEqual(self.client.get("/").status_code, 302)
    def test_branding(self):
        user = get_user_model().objects.create_user("employee", password="test-only-password")
        Branding.objects.create(name="Customer Workspace", color="#123456")
        self.client.force_login(user)
        self.assertContains(self.client.get("/"), "Customer Workspace")
        self.assertEqual(self.client.get("/admin/").status_code, 302)
    def test_invalid_color(self):
        with self.assertRaises(ValidationError):
            Branding(color="invalid").full_clean()

    def test_health(self):
        self.assertEqual(self.client.get("/healthz/").json(), {"status": "ok"})
