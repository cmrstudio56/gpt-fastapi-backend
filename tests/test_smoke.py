import unittest

from starlette.testclient import TestClient

from app.main import app


class SmokeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.client = TestClient(app)

    def test_root_reports_service_metadata(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertEqual(payload["service"], "Isabella - Master Storyteller GPT")
        self.assertIn("endpoints", payload)

    def test_status_is_available_without_credentials(self):
        response = self.client.get("/story/status")
        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertEqual(payload["status"], "online")
        self.assertIn(payload["google_drive"], {"connected", "disconnected"})
        self.assertIn(payload["api_provider"], {"openai", "openrouter"})


if __name__ == "__main__":
    unittest.main()
