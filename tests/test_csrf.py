import unittest
from app import create_app

class CSRFTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.app.config['WTF_CSRF_ENABLED'] = True
        self.client = self.app.test_client()

    def test_tasks_create_fails_without_csrf(self):
        # POST to /tasks/create should fail without CSRF token
        # Flask-WTF returns 400 Bad Request on CSRF failure by default
        response = self.client.post('/tasks/create')
        self.assertEqual(response.status_code, 400)

    def test_tasks_worker_is_exempt(self):
        # POST to /tasks/worker should be exempt from CSRF
        # It should return 200 OK (even if it doesn't do much without real data/credentials)
        response = self.client.post('/tasks/worker')
        # Since client is None in the route, it should still return 200 OK
        self.assertEqual(response.status_code, 200)

if __name__ == '__main__':
    unittest.main()
