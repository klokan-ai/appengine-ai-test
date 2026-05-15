import unittest
from main import app

class TasksSecurityTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_create_task_unauthenticated(self):
        # Attempt to create a task without being logged in
        response = self.app.post('/tasks/create')
        # Now it should return 401
        self.assertEqual(response.status_code, 401, "Should return 401 Unauthorized")

    def test_create_task_authenticated(self):
        # Mocking session
        with self.app.session_transaction() as sess:
            sess['user'] = {'email': 'test@example.com', 'name': 'Test User'}

        response = self.app.post('/tasks/create')
        # Should be 200 (mock_success since no client)
        self.assertEqual(response.status_code, 200, "Should return 200 Success")

if __name__ == '__main__':
    unittest.main()
