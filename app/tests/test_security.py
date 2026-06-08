import unittest
from app import create_app


class SecurityTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config["TESTING"] = True
        self.app.config["SECRET_KEY"] = "test-secret"
        self.client = self.app.test_client()

    def test_tasks_create_requires_auth(self):
        """Test that /tasks/create returns 401 for unauthenticated users."""
        response = self.client.post("/tasks/create")
        self.assertEqual(response.status_code, 401)
        data = response.get_json()
        self.assertEqual(data["error"], "Unauthorized")

    def test_tasks_create_authorized(self):
        """Test that /tasks/create allows authenticated users."""
        with self.client.session_transaction() as sess:
            sess["user"] = {"email": "test@example.com", "name": "Test User"}

        response = self.client.post("/tasks/create")
        # In the mock environment without real Cloud Tasks credentials, it returns 200 (mock_success)
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertIn(data["status"], ["success", "mock_success"])

    def test_tasks_worker_requires_header(self):
        """Test that /tasks/worker returns 403 when the X-AppEngine-QueueName header is missing."""
        response = self.client.post("/tasks/worker")
        self.assertEqual(response.status_code, 403)
        self.assertIn(b"Forbidden", response.data)

    def test_tasks_worker_authorized_with_header(self):
        """Test that /tasks/worker returns 200 when the X-AppEngine-QueueName header is present."""
        headers = {"X-AppEngine-QueueName": "default"}
        response = self.client.post("/tasks/worker", headers=headers)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data, b"OK")


if __name__ == "__main__":
    unittest.main()
