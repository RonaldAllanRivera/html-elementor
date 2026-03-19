from django.test import TestCase
from django.urls import reverse


class SwaggerDocsSmokeTests(TestCase):
    def test_schema_endpoint_exists(self):
        response = self.client.get('/api/schema/')
        self.assertIn(response.status_code, [200, 403])

    def test_swagger_ui_endpoint_exists(self):
        response = self.client.get('/api/docs/')
        self.assertIn(response.status_code, [200, 302, 403])
