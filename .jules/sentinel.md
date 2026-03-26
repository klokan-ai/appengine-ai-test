## 2026-03-26 - [Multiple Security Hardening Measures]
**Vulnerability:** The application lacked CSRF protection, had unprotected task creation/worker endpoints, and was missing essential security headers (X-Frame-Options, X-Content-Type-Options, HSTS).
**Learning:** For Google App Engine Standard applications, the `X-Appengine-Queuename` header is a reliable way to verify that a request to a worker route originates from Cloud Tasks/App Engine, as it is stripped from external requests.
**Prevention:** Always implement CSRF protection (Flask-WTF), verify authentication for sensitive actions, and enforce security headers via middleware or global hooks. Use `csrf.exempt()` for internal worker routes that rely on header verification.
