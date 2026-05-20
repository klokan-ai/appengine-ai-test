import unittest
from app import create_app

class SecurityTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.client = self.app.test_client()

    def test_tasks_create_unauthenticated(self):
        # /tasks/create should require authentication
        response = self.client.post('/tasks/create')
        self.assertEqual(response.status_code, 401)
        self.assertEqual(response.get_json(), {"error": "Unauthorized"})

    def test_tasks_create_authenticated(self):
        # /tasks/create should succeed when authenticated
        with self.client.session_transaction() as sess:
            sess['user'] = {'email': 'test@example.com', 'name': 'Test User'}

        response = self.client.post('/tasks/create')
        # Since client is None in tests (usually), it returns mock_success
        self.assertIn(response.status_code, [200, 201])
        data = response.get_json()
        self.assertIn(data.get("status"), ["success", "mock_success"])

if __name__ == '__main__':
    unittest.main()
