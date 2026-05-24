import unittest
from app import create_app
from flask import session

class SecurityTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.client = self.app.test_client()

    def test_create_task_no_auth(self):
        """Test that /tasks/create requires authentication."""
        response = self.client.post('/tasks/create')
        self.assertEqual(response.status_code, 401)

    def test_create_task_with_auth(self):
        """Test that /tasks/create works when authenticated."""
        with self.client.session_transaction() as sess:
            sess['user'] = {'email': 'test@example.com', 'name': 'Test User'}

        response = self.client.post('/tasks/create')
        self.assertEqual(response.status_code, 200)

    def test_worker_no_header(self):
        """Test that /tasks/worker requires X-AppEngine-QueueName header."""
        response = self.client.post('/tasks/worker', json={'status': 'test'})
        self.assertEqual(response.status_code, 401)

    def test_worker_with_header(self):
        """Test that /tasks/worker works with the correct header."""
        response = self.client.post(
            '/tasks/worker',
            json={'status': 'test'},
            headers={'X-AppEngine-QueueName': 'default'}
        )
        self.assertEqual(response.status_code, 200)

if __name__ == '__main__':
    unittest.main()
