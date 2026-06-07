import unittest
from app import create_app


class SecurityTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config["TESTING"] = True
        self.client = self.app.test_client()

    def test_tasks_create_requires_auth(self):
        # Without being logged in, this should fail with 401 Unauthorized
        response = self.client.post("/tasks/create")
        self.assertEqual(response.status_code, 401)
        self.assertIn("Unauthorized", response.get_json()["error"])

    def test_tasks_create_with_auth(self):
        # With a logged-in user, this should succeed (Mock success due to no client)
        with self.client.session_transaction() as sess:
            sess["user"] = {"email": "test@example.com", "name": "Test User"}

        response = self.client.post("/tasks/create")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["status"], "mock_success")


if __name__ == "__main__":
    unittest.main()
