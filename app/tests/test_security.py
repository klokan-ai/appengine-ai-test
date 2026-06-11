import unittest
from app import create_app


class SecurityTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config["TESTING"] = True
        self.client = self.app.test_client()

    def test_tasks_create_unauthorized(self):
        """Test that /tasks/create is protected by login_required."""
        response = self.client.post("/tasks/create")
        self.assertEqual(response.status_code, 401)
        data = response.get_json()
        self.assertEqual(data["error"], "Unauthorized")

    def test_tasks_create_authorized(self):
        """Test that /tasks/create is accessible when logged in."""
        with self.client.session_transaction() as sess:
            sess["user"] = {"name": "Sentinel", "email": "sentinel@example.com"}

        response = self.client.post("/tasks/create")
        # Since we don't have real Cloud Tasks client, it should return mock success (200)
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data["status"], "mock_success")


if __name__ == "__main__":
    unittest.main()
