import unittest
from app import create_app
from flask import session

class SecurityTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.app.config['SECRET_KEY'] = 'test-secret-key'
        self.client = self.app.test_client()

    def test_create_task_unauthenticated(self):
        """Test that /tasks/create requires authentication."""
        response = self.client.post('/tasks/create')
        self.assertEqual(response.status_code, 401)

    def test_worker_unauthorized(self):
        """Test that /tasks/worker requires X-AppEngine-QueueName header."""
        response = self.client.post('/tasks/worker', json={"status": "test"})
        self.assertEqual(response.status_code, 401)

    def test_worker_authorized(self):
        """Test that /tasks/worker accepts request with header."""
        headers = {'X-AppEngine-QueueName': 'default'}
        response = self.client.post('/tasks/worker', json={"status": "test"}, headers=headers)
        self.assertEqual(response.status_code, 200)

if __name__ == '__main__':
    unittest.main()
