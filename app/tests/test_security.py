import unittest
from app import create_app

class SecurityTest(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.app.config['SECRET_KEY'] = 'test-secret'
        self.client = self.app.test_client()

    def test_tasks_create_requires_auth(self):
        """Test that /tasks/create is protected by login_required."""
        response = self.client.post('/tasks/create')
        self.assertEqual(response.status_code, 401)
        self.assertIn("Authentication required", response.get_data(as_text=True))

        with self.client.session_transaction() as sess:
            sess['user'] = {'email': 'test@example.com', 'name': 'Test User'}

        response = self.client.post('/tasks/create')
        self.assertEqual(response.status_code, 200)

    def test_tasks_worker_requires_header(self):
        """Test that /tasks/worker requires X-AppEngine-QueueName header."""
        response = self.client.post('/tasks/worker')
        self.assertEqual(response.status_code, 403)

        response = self.client.post('/tasks/worker', headers={'X-AppEngine-QueueName': 'default'})
        self.assertEqual(response.status_code, 200)

if __name__ == '__main__':
    unittest.main()
