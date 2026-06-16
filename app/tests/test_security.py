import unittest
from main import app


class SecurityTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_create_task_unauthenticated(self):
        """Test that /tasks/create requires authentication."""
        response = self.app.post("/tasks/create")
        # We expect a 401 Unauthorized because the user is not in session
        self.assertEqual(response.status_code, 401)
        self.assertEqual(
            response.get_json(),
            {"error": "Unauthorized", "message": "Authentication required"},
        )

    def test_create_task_authenticated(self):
        """Test that /tasks/create works when authenticated."""
        with self.app.session_transaction() as sess:
            sess["user"] = {"email": "test@example.com", "name": "Test User"}

        response = self.app.post("/tasks/create")
        # Should be 200 (or success based on current mock implementation)
        self.assertEqual(response.status_code, 200)
        self.assertIn("task_id", response.get_json())


if __name__ == "__main__":
    unittest.main()
