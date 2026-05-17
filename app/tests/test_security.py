import unittest
from app import create_app

class SecurityTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.client = self.app.test_client()

    def test_create_task_unauthenticated(self):
        # Attempt to create a task without being logged in
        response = self.client.post('/tasks/create')
        self.assertEqual(response.status_code, 401, "Unauthenticated users should not be able to create tasks.")

    def test_worker_unverified(self):
        # Attempt to call the worker without the correct headers
        response = self.client.post('/tasks/worker')
        self.assertEqual(response.status_code, 403, "Unverified worker requests should be forbidden.")

    def test_worker_verified(self):
        # Call the worker with the correct header
        headers = {'X-AppEngine-QueueName': 'default'}
        response = self.client.post('/tasks/worker', headers=headers)
        self.assertEqual(response.status_code, 200, "Verified worker requests should be allowed.")

if __name__ == '__main__':
    unittest.main()
