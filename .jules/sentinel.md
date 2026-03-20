## 2026-03-20 - [CSRF Protection in Flask App Engine Apps]
**Vulnerability:** The application was missing Cross-Site Request Forgery (CSRF) protection on the task creation endpoint.
**Learning:** Standard Flask forms are vulnerable to CSRF unless a library like Flask-SeaSurf or Flask-WTF is explicitly used. In an App Engine environment, CSRF protection is crucial as user sessions are often handled via cookies.
**Prevention:** Always initialize a CSRF protection library (e.g., SeaSurf) at the app level and ensure all POST forms include the CSRF token.
