import unittest
from app import create_app
from flask import session

class TaskSecurityTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.app.config['SECRET_KEY'] = 'test-secret'
        self.client = self.app.test_client()

    def test_create_task_unauthorized(self):
        """Test that unauthenticated users cannot create tasks."""
        response = self.client.post('/tasks/create')
        self.assertEqual(response.status_code, 401)
        self.assertIn(b'Unauthorized', response.data)

    def test_create_task_authorized(self):
        """Test that authenticated users can create tasks."""
        with self.client.session_transaction() as sess:
            sess['user'] = {'email': 'test@example.com', 'name': 'Test User'}

        response = self.client.post('/tasks/create')
        # In test environment with no credentials, it returns mock_success (200)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'mock_success', response.data)

    def test_worker_unauthorized(self):
        """Test that worker endpoint requires X-AppEngine-QueueName header."""
        response = self.client.post('/tasks/worker', json={'status': 'test'})
        self.assertEqual(response.status_code, 403)
        self.assertIn(b'Forbidden', response.data)

    def test_worker_authorized(self):
        """Test that worker endpoint accepts requests with proper header."""
        headers = {'X-AppEngine-QueueName': 'default'}
        response = self.client.post('/tasks/worker', json={'status': 'test'}, headers=headers)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data, b'OK')

if __name__ == '__main__':
    unittest.main()
