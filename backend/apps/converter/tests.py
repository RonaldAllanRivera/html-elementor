from django.test import TestCase
from rest_framework.test import APIRequestFactory

from apps.converter.parser import HTMLParser, ElementorBuilder
from apps.converter.views_simple import convert_html, health_check


class ConverterPhase1Tests(TestCase):
    def test_parser_extracts_hero_content(self):
        html = '''
        <section class="hero" style="background:#123456">
            <h1>Welcome</h1>
            <p>Convert this page</p>
            <a class="btn" href="/start">Start</a>
        </section>
        '''
        parsed = HTMLParser(html).parse()

        self.assertIsNotNone(parsed["hero"])
        self.assertEqual(parsed["hero"]["h1"], "Welcome")
        self.assertEqual(parsed["hero"]["background_color"], "#123456")

    def test_builder_returns_valid_elementor_json(self):
        parsed = {
            "hero": {
                "h1": "Welcome",
                "p": "Convert this page",
                "buttons": [{"text": "Start", "url": "/start", "classes": ["btn"]}],
                "styles": "",
                "background_color": "#123456",
            },
            "sections": [],
            "headings": [],
            "text_blocks": [],
            "buttons": [],
            "tables": [],
            "card_grids": [],
        }
        builder = ElementorBuilder(parsed)
        output = builder.build()

        self.assertTrue(builder.validate(output))
        self.assertEqual(output["version"], "0.4")
        self.assertGreaterEqual(len(output["content"]), 1)

    def test_convert_endpoint_returns_success(self):
        factory = APIRequestFactory()
        request = factory.post(
            "/api/convert/",
            {"html_content": "<section class='hero'><h1>Hello</h1><p>World</p></section>", "filename": "sample.html"},
            format="json",
        )

        response = convert_html(request)
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.data["success"])
        self.assertEqual(response.data["filename"], "sample.json")

    def test_health_check_returns_ok(self):
        factory = APIRequestFactory()
        request = factory.get("/api/health/")

        response = health_check(request)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["status"], "ok")
