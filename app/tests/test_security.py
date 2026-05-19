import unittest
from flask import session
from app import create_app

class SecurityTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.app.secret_key = 'test-secret'
        self.client = self.app.test_client()

    def test_create_task_unauthenticated(self):
        """Test that /tasks/create requires authentication."""
        response = self.client.post('/tasks/create')
        self.assertEqual(response.status_code, 401)
        data = response.get_json()
        self.assertEqual(data.get("error"), "Unauthorized")

    def test_create_task_authenticated(self):
        """Test that /tasks/create works when authenticated."""
        with self.client as c:
            with c.session_transaction() as sess:
                sess['user'] = {'email': 'test@example.com', 'name': 'Test User'}

            response = c.post('/tasks/create')
            self.assertEqual(response.status_code, 200)
            data = response.get_json()
            self.assertIn(data.get("status"), ["success", "mock_success"])

if __name__ == '__main__':
    unittest.main()
