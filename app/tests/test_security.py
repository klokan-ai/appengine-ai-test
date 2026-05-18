import unittest
from main import app

class SecurityTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_create_task_no_auth(self):
        # Ensure that /tasks/create requires authentication
        response = self.app.post('/tasks/create')
        # If it returns 200, it means anyone can trigger a task
        self.assertEqual(response.status_code, 401, "Expected 401 Unauthorized for /tasks/create without session")

    def test_worker_no_header(self):
        # Ensure that /tasks/worker requires the X-AppEngine-QueueName header
        response = self.app.post('/tasks/worker')
        self.assertEqual(response.status_code, 403, "Expected 403 Forbidden for /tasks/worker without proper header")

    def test_worker_with_header(self):
        # Ensure that /tasks/worker accepts the request with the header
        response = self.app.post('/tasks/worker', headers={'X-AppEngine-QueueName': 'default'})
        self.assertEqual(response.status_code, 200, "Expected 200 OK for /tasks/worker with proper header")

if __name__ == '__main__':
    unittest.main()
