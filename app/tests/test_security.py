import unittest
from app import create_app


class SecurityTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config["TESTING"] = True
        self.client = self.app.test_client()

    def test_create_task_unauthenticated(self):
        """Test that unauthenticated requests to /tasks/create are rejected with 401."""
        response = self.client.post("/tasks/create")
        self.assertEqual(response.status_code, 401)
        data = response.get_json()
        self.assertEqual(data["error"], "Unauthorized")

    def test_create_task_authenticated(self):
        """Test that authenticated requests to /tasks/create are allowed."""
        with self.client.session_transaction() as sess:
            sess["user"] = {"email": "test@example.com", "name": "Test User"}

        response = self.client.post("/tasks/create")
        # Since we are in a mock environment (no Cloud Tasks client), it should return 200
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data["status"], "mock_success")


if __name__ == "__main__":
    unittest.main()
