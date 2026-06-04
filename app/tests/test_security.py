import unittest
from app import create_app
from flask import session

class SecurityTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.client = self.app.test_client()

    def test_create_task_unauthenticated(self):
        """Test that /tasks/create requires authentication."""
        response = self.client.post('/tasks/create')
        self.assertEqual(response.status_code, 401)
        self.assertEqual(response.get_json(), {"error": "Unauthorized"})

    def test_create_task_authenticated(self):
        """Test that /tasks/create allows authenticated users."""
        with self.client.session_transaction() as sess:
            sess['user'] = {'email': 'test@example.com', 'name': 'Test User'}

        response = self.client.post('/tasks/create')
        # In this environment, client is None so it returns mock_success
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()['status'], 'mock_success')

if __name__ == '__main__':
    unittest.main()
