import unittest
from main import app

class SecurityTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_create_task_requires_auth(self):
        # Unauthenticated request
        response = self.app.post('/tasks/create')
        self.assertEqual(response.status_code, 401, "Expected 401 Unauthorized for unauthenticated access to /tasks/create")
        data = response.get_json()
        self.assertEqual(data['error'], 'Unauthorized')

    def test_create_task_authenticated(self):
        # Authenticated request
        with self.app.session_transaction() as sess:
            sess['user'] = {'email': 'test@example.com', 'name': 'Test User'}

        response = self.app.post('/tasks/create')
        # Since we are using mock client in tests, it should return 200 or something indicating success
        self.assertIn(response.status_code, [200, 302])
        if response.status_code == 200:
            data = response.get_json()
            self.assertIn(data['status'], ['success', 'mock_success'])

if __name__ == '__main__':
    unittest.main()
