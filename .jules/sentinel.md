## 2026-03-23 - CSRF Protection and Security Headers
**Vulnerability:** The application was missing CSRF protection on POST requests and standard security headers.
**Learning:** For Google App Engine, the `/tasks/worker` endpoint must be exempt from standard Flask-WTF CSRF protection because it's called by the Cloud Tasks service.
**Prevention:** Always verify requests to internal task handlers using the `X-Appengine-Queuename` header, which App Engine strips from external requests.
