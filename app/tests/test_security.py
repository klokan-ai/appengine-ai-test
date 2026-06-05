import unittest
from main import app
from flask import session

class SecurityTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app
        self.app.config['TESTING'] = True
        self.client = self.app.test_client()

    def test_create_task_unauthenticated(self):
        # Ensure /tasks/create returns 401 or redirects to login if unauthenticated
        # Currently it probably returns 200 (mock success)
        response = self.client.post('/tasks/create')
        self.assertEqual(response.status_code, 401, "Unauthenticated user should not be able to create tasks")

    def test_create_task_authenticated(self):
        with self.client.session_transaction() as sess:
            sess['user'] = {'email': 'test@example.com', 'name': 'Test User'}

        response = self.client.post('/tasks/create')
        # Should NOT be 401. Since we are in mock mode (no client), it should be 200 with mock_success
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'mock_success', response.data)

if __name__ == '__main__':
    unittest.main()
