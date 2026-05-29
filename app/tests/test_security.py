import unittest
from flask import session
from app import create_app

class SecurityTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.client = self.app.test_client()

    def test_create_task_unauthenticated(self):
        """Verify that task creation requires an authenticated session."""
        response = self.client.post('/tasks/create')
        self.assertEqual(response.status_code, 401)
        self.assertIn(b'Unauthorized', response.data)

    def test_create_task_authenticated(self):
        """Verify that task creation works when authenticated."""
        with self.client.session_transaction() as sess:
            sess['user'] = {'email': 'test@example.com', 'name': 'Test User'}

        response = self.client.post('/tasks/create')
        # Should return 200 (mock or real success)
        self.assertEqual(response.status_code, 200)

    def test_worker_no_header(self):
        """Verify that the worker endpoint rejects requests without the Cloud Tasks header."""
        response = self.client.post('/tasks/worker', json={'status': 'test'})
        self.assertEqual(response.status_code, 403)

    def test_worker_with_header(self):
        """Verify that the worker endpoint accepts requests with the Cloud Tasks header."""
        headers = {'X-AppEngine-QueueName': 'default'}
        response = self.client.post('/tasks/worker', headers=headers, json={'status': 'test'})
        self.assertEqual(response.status_code, 200)

if __name__ == '__main__':
    unittest.main()
