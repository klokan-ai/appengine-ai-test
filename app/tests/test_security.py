import unittest
from app import create_app


class SecurityTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config["TESTING"] = True
        self.client = self.app.test_client()

    def test_create_task_no_auth(self):
        """Test that /tasks/create requires authentication (returns 401)."""
        response = self.client.post("/tasks/create")
        self.assertEqual(response.status_code, 401)
        data = response.get_json()
        self.assertEqual(data["error"], "Unauthorized")

    def test_create_task_with_auth(self):
        """Test that /tasks/create allows authenticated users (returns 200)."""
        with self.client.session_transaction() as sess:
            sess["user"] = {"email": "test@example.com", "name": "Test User"}

        response = self.client.post("/tasks/create")
        # Since we are mocking the client, it should return 200 with mock_success
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data["status"], "mock_success")


if __name__ == "__main__":
    unittest.main()
