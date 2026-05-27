import unittest
from main import app
from flask import session

class SecurityTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app
        self.client = self.app.test_client()
        self.app.config['TESTING'] = True

    def test_tasks_create_unauthorized(self):
        """Test that /tasks/create requires an authenticated session."""
        response = self.client.post('/tasks/create')
        # This will fail initially (return 200) until the fix is applied.
        self.assertEqual(response.status_code, 401)

    def test_tasks_worker_unauthorized(self):
        """Test that /tasks/worker requires App Engine queue headers."""
        response = self.client.post('/tasks/worker', json={"status": "Exploit"})
        # This will fail initially (return 200) until the fix is applied.
        self.assertEqual(response.status_code, 401)

    def test_tasks_create_authorized(self):
        """Test that /tasks/create works when authenticated."""
        with self.client.session_transaction() as sess:
            sess['user'] = {'email': 'test@example.com', 'name': 'Test User'}

        response = self.client.post('/tasks/create')
        # We expect 200 since the user is "logged in" in the session.
        self.assertEqual(response.status_code, 200)

    def test_tasks_worker_authorized(self):
        """Test that /tasks/worker works with correct App Engine headers."""
        response = self.client.post('/tasks/worker',
                                    headers={'X-AppEngine-QueueName': 'default'},
                                    json={"status": "Valid Task"})
        self.assertEqual(response.status_code, 200)

if __name__ == '__main__':
    unittest.main()
