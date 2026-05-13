import unittest
from app import create_app

class SecurityTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.client = self.app.test_client()

    def test_tasks_create_requires_auth(self):
        # 1. Test unauthenticated request
        response = self.client.post('/tasks/create')
        print(f"Unauthenticated response status: {response.status_code}")
        print(f"Unauthenticated response data: {response.get_data(as_text=True)}")

        self.assertEqual(response.status_code, 401)
        self.assertIn("Unauthorized", response.get_data(as_text=True))
        print("SUCCESS: /tasks/create blocked unauthenticated request with 401.")

    def test_tasks_create_authenticated(self):
        # 2. Test authenticated request
        with self.client.session_transaction() as sess:
            sess['user'] = {'email': 'test@example.com', 'name': 'Test User'}

        response = self.client.post('/tasks/create')
        print(f"Authenticated response status: {response.status_code}")
        print(f"Authenticated response data: {response.get_data(as_text=True)}")

        # Should now be allowed to proceed (mock_success since no client in test)
        self.assertEqual(response.status_code, 200)
        self.assertIn("mock_success", response.get_data(as_text=True))
        print("SUCCESS: /tasks/create allowed authenticated request.")

if __name__ == '__main__':
    unittest.main()
