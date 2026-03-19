from django.test import TestCase

from apps.organizations.models import Organization
from apps.users.models import User


class UserTests(TestCase):
    def test_role_helpers_work(self):
        org = Organization.objects.create(name="Acme Studio", slug="acme-studio")
        user = User.objects.create_user(
            username="owner",
            email="owner@example.com",
            password="testpass123",
            organization=org,
            role="owner",
        )

        self.assertTrue(user.is_owner)
        self.assertTrue(user.is_admin)
        self.assertEqual(str(user), "owner (Acme Studio)")
