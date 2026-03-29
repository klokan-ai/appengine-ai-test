## 2026-03-29 - [Cross-Site Request Forgery (CSRF) Protection]
**Vulnerability:** The application was missing global CSRF protection, allowing potential attackers to perform actions on behalf of authenticated users via malicious sites.
**Learning:** For Flask 3.x, Flask-WTF is the recommended way to handle CSRF protection as other older libraries like Flask-SeaSurf are no longer compatible.
**Prevention:** Always initialize `CSRFProtect` in the app factory and include the CSRF token in all state-changing HTML forms (`POST`, `PUT`, etc.).
