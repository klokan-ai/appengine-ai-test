import unittest
from app import create_app

class CSRFTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.app.config['WTF_CSRF_ENABLED'] = True
        self.client = self.app.test_client()

    def test_post_without_csrf_fails(self):
        # A POST request without a CSRF token should return 400 when CSRF is enabled.
        response = self.client.post('/tasks/create')
        self.assertEqual(response.status_code, 400)

    def test_worker_exempt_from_csrf(self):
        # The worker endpoint should be exempt from CSRF protection.
        response = self.client.post('/tasks/worker', json={'status': 'test'})
        self.assertEqual(response.status_code, 200)

if __name__ == '__main__':
    unittest.main()
