import unittest
from app import create_app

class SecurityTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.client = self.app.test_client()

    def test_create_task_unauthenticated(self):
        # Ensure that an unauthenticated user cannot create a task
        response = self.client.post('/tasks/create')
        self.assertEqual(response.status_code, 401)

    def test_create_task_authenticated(self):
        # Ensure that an authenticated user can create a task
        with self.client.session_transaction() as sess:
            sess['user'] = {'email': 'test@example.com', 'name': 'Test User'}

        response = self.client.post('/tasks/create')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json['status'], 'mock_success')

    def test_worker_endpoint_protection(self):
        # Ensure that the worker endpoint is only accessible if X-AppEngine-QueueName is present
        response = self.client.post('/tasks/worker', json={"status": "test"})
        self.assertEqual(response.status_code, 403)

    def test_worker_endpoint_success(self):
        # Ensure that the worker endpoint is accessible if X-AppEngine-QueueName is present
        headers = {'X-AppEngine-QueueName': 'default'}
        response = self.client.post('/tasks/worker', json={"status": "test"}, headers=headers)
        self.assertEqual(response.status_code, 200)

if __name__ == '__main__':
    unittest.main()
