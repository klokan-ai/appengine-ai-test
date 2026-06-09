import unittest
from main import app
from flask import session

class SecurityTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app
        self.client = self.app.test_client()
        self.app.config['TESTING'] = True

    def test_tasks_create_requires_auth(self):
        """Test that /tasks/create returns 401 for anonymous users."""
        response = self.client.post('/tasks/create')
        self.assertEqual(response.status_code, 401)
        data = response.get_json()
        self.assertEqual(data['error'], 'Unauthorized')

    def test_tasks_create_allows_authenticated(self):
        """Test that /tasks/create allows authenticated users."""
        with self.client as c:
            with c.session_transaction() as sess:
                sess['user'] = {'email': 'test@example.com', 'name': 'Test User'}

            response = c.post('/tasks/create')
            # Should be 200 now (or 200 mock success)
            self.assertEqual(response.status_code, 200)
            data = response.get_json()
            self.assertIn(data['status'], ['success', 'mock_success'])

if __name__ == '__main__':
    unittest.main()
