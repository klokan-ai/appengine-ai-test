## 2026-04-29 - Missing CSRF Protection and Session Hardening in Flask
**Vulnerability:** The application was missing CSRF protection on POST endpoints and had permissive session cookie settings. It also lacked an authentication check on the task creation endpoint.
**Learning:** Flask-WTF is a reliable way to add CSRF protection to Flask 3.x, and session security should be explicitly configured using `SESSION_COOKIE_HTTPONLY`, `SESSION_COOKIE_SECURE`, and `SESSION_COOKIE_SAMESITE`.
**Prevention:** Always use a CSRF protection library like Flask-WTF and harden session cookies by default in all production environments. Ensure all state-changing endpoints (POST/PUT/DELETE) have both authentication and CSRF checks.
