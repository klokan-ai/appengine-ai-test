## 2026-04-11 - CSRF Protection and Task Authentication
**Vulnerability:** Missing CSRF protection and lack of authentication on the task creation endpoint allowed any visitor (or malicious site via CSRF) to trigger Cloud Tasks.
**Learning:** Flask-SeaSurf, often used for CSRF, is incompatible with Flask 3.x. Flask-WTF is the modern standard but requires explicit token handling in templates.
**Prevention:** Always use `Flask-WTF` for CSRF protection in Flask 3.x+ apps and ensure all state-changing endpoints (POST/PUT/DELETE) verify both CSRF tokens and user authentication/authorization.
