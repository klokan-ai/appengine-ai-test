import unittest
from flask import session
from app import create_app

class SecurityTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.client = self.app.test_client()

    def test_tasks_create_unauthenticated(self):
        """Test that /tasks/create returns 401 when user is not logged in."""
        response = self.client.post('/tasks/create')
        self.assertEqual(response.status_code, 401)
        self.assertIn(b"Unauthorized", response.data)

    def test_tasks_create_authenticated(self):
        """Test that /tasks/create returns 200 when user is logged in."""
        with self.client.session_transaction() as sess:
            sess['user'] = {'email': 'test@example.com', 'name': 'Test User'}

        response = self.client.post('/tasks/create')
        # In test environment without Cloud Tasks client, it returns mock_success (200)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"mock_success", response.data)

    def test_tasks_worker_no_header(self):
        """Test that /tasks/worker returns 403 when X-AppEngine-QueueName header is missing."""
        response = self.client.post('/tasks/worker')
        self.assertEqual(response.status_code, 403)
        self.assertIn(b"Forbidden", response.data)

    def test_tasks_worker_with_header(self):
        """Test that /tasks/worker returns 200 when X-AppEngine-QueueName header is present."""
        response = self.client.post('/tasks/worker', headers={'X-AppEngine-QueueName': 'default'})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data, b"OK")

if __name__ == '__main__':
    unittest.main()
