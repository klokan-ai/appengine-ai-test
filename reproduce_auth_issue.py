
import unittest
from main import create_app

class SecurityTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.client = self.app.test_client()

    def test_tasks_create_requires_auth(self):
        # Attempt to create a task without being logged in
        response = self.client.post('/tasks/create')
        print(f"/tasks/create (unauth) status code: {response.status_code}")
        self.assertEqual(response.status_code, 401, "Endpoint /tasks/create should be protected and return 401")

    def test_tasks_create_with_auth(self):
        # Mocking session
        with self.client.session_transaction() as sess:
            sess['user'] = {'name': 'Test User', 'email': 'test@example.com'}

        response = self.client.post('/tasks/create')
        print(f"/tasks/create (auth) status code: {response.status_code}")
        # Should return 200 (mock success) or whatever the logic does when authenticated
        self.assertEqual(response.status_code, 200)

    def test_tasks_worker_requires_headers(self):
        # Attempt to call worker without Cloud Tasks headers
        response = self.client.post('/tasks/worker', json={"status": "Exploit"})
        print(f"/tasks/worker (no headers) status code: {response.status_code}")
        self.assertEqual(response.status_code, 403, "Endpoint /tasks/worker should require Cloud Tasks headers")

    def test_tasks_worker_with_headers(self):
        # Call worker with Cloud Tasks headers
        headers = {'X-AppEngine-QueueName': 'default'}
        response = self.client.post('/tasks/worker', json={"status": "Valid"}, headers=headers)
        print(f"/tasks/worker (with headers) status code: {response.status_code}")
        self.assertEqual(response.status_code, 200)

if __name__ == '__main__':
    unittest.main()
