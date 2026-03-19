from django.test import TestCase

from apps.organizations.models import Organization


class OrganizationTests(TestCase):
    def test_slug_is_generated_from_name(self):
        org = Organization.objects.create(name="Acme Studio", slug="")
        self.assertEqual(org.slug, "acme-studio")

    def test_string_representation_returns_name(self):
        org = Organization.objects.create(name="Acme Studio", slug="acme-studio")
        self.assertEqual(str(org), "Acme Studio")
