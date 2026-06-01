import unittest
from app import create_app

class SecurityTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.client = self.app.test_client()

    def test_create_task_unauthenticated(self):
        """Test that /tasks/create requires authentication."""
        response = self.client.post('/tasks/create')
        self.assertEqual(response.status_code, 401)
        self.assertEqual(response.json, {"error": "Unauthorized"})

    def test_create_task_authenticated(self):
        """Test that /tasks/create allows authenticated users."""
        with self.client.session_transaction() as sess:
            sess['user'] = {'email': 'test@example.com', 'name': 'Test User'}

        response = self.client.post('/tasks/create')
        # Since client is None in test environment, it returns mock_success
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json['status'], 'mock_success')

    def test_worker_unauthorized_source(self):
        """Test that /tasks/worker requires Cloud Task headers."""
        response = self.client.post('/tasks/worker', json={'status': 'test'})
        self.assertEqual(response.status_code, 403)
        self.assertEqual(response.data.decode(), "Forbidden")

    def test_worker_authorized_source(self):
        """Test that /tasks/worker allows requests with Cloud Task headers."""
        headers = {'X-AppEngine-QueueName': 'default'}
        response = self.client.post('/tasks/worker',
                                   json={'status': 'test'},
                                   headers=headers)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data.decode(), "OK")

if __name__ == '__main__':
    unittest.main()
