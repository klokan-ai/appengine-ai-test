import unittest
from app import create_app

class SecurityTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.client = self.app.test_client()

    def test_create_task_no_auth(self):
        """Test that /tasks/create requires authentication."""
        response = self.client.post('/tasks/create')
        # We expect 401 Unauthorized if not logged in
        self.assertEqual(response.status_code, 401, "Endpoint /tasks/create should require authentication")

    def test_worker_no_header(self):
        """Test that /tasks/worker requires X-Appengine-Queuename header."""
        response = self.client.post('/tasks/worker')
        # We expect 403 Forbidden if the header is missing
        self.assertEqual(response.status_code, 403, "Endpoint /tasks/worker should require AppEngine Task headers")

    def test_create_task_with_auth(self):
        """Test that /tasks/create works when authenticated."""
        with self.client.session_transaction() as sess:
            sess['user'] = {'email': 'test@example.com', 'name': 'Test User'}

        response = self.client.post('/tasks/create')
        # Status should be 200 since we're using a mock client (no GCP credentials)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'mock_success', response.data)

    def test_worker_with_header(self):
        """Test that /tasks/worker works with correct header."""
        response = self.client.post('/tasks/worker',
                                   headers={'X-AppEngine-QueueName': 'default'},
                                   json={'status': 'test-status'})
        self.assertEqual(response.status_code, 200)

if __name__ == '__main__':
    unittest.main()
