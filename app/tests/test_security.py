import unittest
from app import create_app


class SecurityTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config["TESTING"] = True
        self.client = self.app.test_client()

    def test_tasks_create_unauthenticated(self):
        # Now it should return 401
        response = self.client.post("/tasks/create")
        self.assertEqual(
            response.status_code,
            401,
            "Unauthenticated access to /tasks/create should be blocked",
        )

    def test_tasks_create_authenticated(self):
        # Mocking an authenticated session
        with self.client as c:
            with c.session_transaction() as sess:
                sess["user"] = {"email": "test@example.com", "name": "Test User"}

            response = c.post("/tasks/create")
            # Should be 200 (mock_success in this environment)
            self.assertEqual(response.status_code, 200)

    def test_tasks_worker_external_access(self):
        # Now it should return 403 because X-AppEngine-QueueName header is missing
        response = self.client.post("/tasks/worker", json={"status": "evil"})
        self.assertEqual(
            response.status_code,
            403,
            "External access to /tasks/worker should be blocked",
        )

    def test_tasks_worker_internal_access(self):
        # Should be 200 if the header is present
        response = self.client.post(
            "/tasks/worker",
            headers={"X-AppEngine-QueueName": "default"},
            json={"status": "good"},
        )
        self.assertEqual(response.status_code, 200)


if __name__ == "__main__":
    unittest.main()
