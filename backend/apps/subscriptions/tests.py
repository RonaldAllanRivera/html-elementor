from django.test import TestCase
from django.utils import timezone

from apps.organizations.models import Organization
from apps.subscriptions.models import Plan, Subscription


class SubscriptionTests(TestCase):
    def setUp(self):
        self.organization = Organization.objects.create(name="Acme Studio", slug="acme-studio")
        self.plan = Plan.objects.create(
            name="Pro",
            slug="pro",
            stripe_price_id="",
            max_conversions_per_month=1000,
            max_file_size_mb=20,
            max_team_members=5,
            price_monthly="29.00",
        )

    def test_plan_string_representation(self):
        self.assertEqual(str(self.plan), "Pro ($29.00/mo)")

    def test_subscription_string_representation(self):
        subscription = Subscription.objects.create(
            organization=self.organization,
            plan=self.plan,
            stripe_subscription_id="",
            status="active",
            current_period_start=timezone.now(),
            current_period_end=timezone.now(),
        )
        self.assertIn("Acme Studio - Pro", str(subscription))
