import unittest
from app import create_app
from flask import session

class SecurityTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.client = self.app.test_client()

    def test_create_task_unauthenticated(self):
        """Test that /tasks/create requires authentication."""
        response = self.client.post('/tasks/create')
        # Currently this returns 200 (or 500 if it fails elsewhere, but it's not blocked by auth)
        # We want it to return 401 or 302 redirect to login.
        # Since it's an AJAX-like POST returning JSON, 401 is better.
        self.assertEqual(response.status_code, 401, "Endpoint should require authentication")

    def test_worker_unauthorized(self):
        """Test that /tasks/worker requires GAE header."""
        response = self.client.post('/tasks/worker')
        # Currently this returns 200.
        # We want it to return 401 or 403 if the GAE header is missing.
        self.assertEqual(response.status_code, 401, "Worker endpoint should require GAE header")

if __name__ == '__main__':
    unittest.main()
