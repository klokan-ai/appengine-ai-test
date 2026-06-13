import unittest
from main import app


class SecurityTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_create_task_unauthorized(self):
        """Test that /tasks/create returns 401 for unauthenticated users."""
        response = self.app.post("/tasks/create")
        self.assertEqual(response.status_code, 401)
        data = response.get_json()
        self.assertEqual(data["error"], "Unauthorized")

    def test_create_task_authorized(self):
        """Test that /tasks/create is accessible for authenticated users."""
        with self.app as c:
            with c.session_transaction() as sess:
                sess["user"] = {"email": "test@example.com", "name": "Test User"}

            response = c.post("/tasks/create")
            # Should return 200 since we're mocking the success/mock case
            self.assertEqual(response.status_code, 200)
            data = response.get_json()
            self.assertIn(data["status"], ["success", "mock_success"])


if __name__ == "__main__":
    unittest.main()
