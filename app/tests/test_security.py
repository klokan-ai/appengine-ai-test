import unittest
from app import create_app
from flask import session

class SecurityTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.app.config['DEBUG'] = False
        self.client = self.app.test_client()

    def test_create_task_unauthenticated(self):
        # This should fail with 401 Unauthorized
        response = self.client.post('/tasks/create')
        self.assertEqual(response.status_code, 401)

    def test_create_task_authenticated(self):
        # This should succeed when authenticated
        with self.client.session_transaction() as sess:
            sess['user'] = {'email': 'test@example.com', 'name': 'Test User'}

        response = self.client.post('/tasks/create')
        # Since it's in a test environment without GCP credentials, it should return mock_success (200)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'mock_success', response.data)

    def test_worker_unauthorized(self):
        # This should fail with 403 Forbidden
        response = self.client.post('/tasks/worker', json={"status": "evil"})
        self.assertEqual(response.status_code, 403)

    def test_worker_authorized(self):
        # This should succeed with the correct header
        headers = {'X-AppEngine-QueueName': 'default'}
        response = self.client.post('/tasks/worker',
                                    json={"status": "legit"},
                                    headers=headers)
        self.assertEqual(response.status_code, 200)

if __name__ == '__main__':
    unittest.main()
