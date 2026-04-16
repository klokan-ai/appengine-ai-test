## 2026-04-16 - CSRF and Authentication for Task Creation

**Vulnerability:** The `/tasks/create` endpoint lacked CSRF protection and authentication, allowing anyone to trigger background tasks.
**Learning:** In Flask 3.x, `Flask-WTF` should be used instead of `Flask-SeaSurf` (which is incompatible with the removed `_app_ctx_stack`). CSRF protection must be initialized globally, but webhooks (like Cloud Tasks workers) must be explicitly exempted using `csrf.exempt()`.
**Prevention:** Always initialize `CSRFProtect` in the app factory and ensure every state-changing endpoint (POST/PUT/DELETE) checks for an authenticated session.
