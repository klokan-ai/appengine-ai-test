## 2026-03-19 - [Flask-SeaSurf Incompatibility with Flask 3.x]
**Vulnerability:** Missing CSRF protection.
**Learning:** `Flask-SeaSurf` (v1.1.1) is incompatible with Flask 3.x due to reliance on deprecated `_app_ctx_stack`.
**Prevention:** Use `Flask-WTF` for CSRF protection in Flask 3.x projects or ensure library compatibility with the latest Flask version.
