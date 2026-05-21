import unittest
from app import create_app

class SecurityTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.client = self.app.test_client()

    def test_tasks_create_requires_auth(self):
        # Verify that task creation requires an authenticated user session
        response = self.client.post('/tasks/create')
        self.assertEqual(response.status_code, 401)

if __name__ == '__main__':
    unittest.main()
