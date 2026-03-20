import unittest
import re
from app import create_app

class CSRFTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config['TESTING'] = True

        @self.app.route("/health")
        def health():
            return "OK", 200

        self.client = self.app.test_client()

    def test_tasks_create_requires_csrf(self):
        # A POST request without a CSRF token should be rejected (403)
        response = self.client.post('/tasks/create')
        self.assertEqual(response.status_code, 403)

    def test_tasks_create_with_csrf_success(self):
        # 1. Get the index page to receive a CSRF cookie/token
        # Since 'user' is not in session, the form isn't rendered in index.html
        # We need to mock a user session or check another way.
        with self.client.session_transaction() as sess:
            sess['user'] = {'name': 'Test User', 'email': 'test@example.com'}

        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)

        # 2. Extract CSRF token from the form in HTML
        html = response.get_data(as_text=True)
        # Search for: <input type="hidden" name="_csrf_token" value="([a-zA-Z0-9]+)">
        # SeaSurf uses a hex string or similar
        match = re.search(r'name="_csrf_token" value="([a-f0-9]+)"', html)
        self.assertIsNotNone(match, "CSRF token should be present in the HTML")
        csrf_token = match.group(1)

        # 3. Submit POST request with the token in the form data
        response = self.client.post('/tasks/create', data={'_csrf_token': csrf_token})
        # If it passed CSRF, it should return 200 (mock success)
        self.assertEqual(response.status_code, 200)

    def test_health_check_exempt(self):
        # GET requests should not require CSRF
        response = self.client.get('/health')
        self.assertEqual(response.status_code, 200)

if __name__ == '__main__':
    unittest.main()
