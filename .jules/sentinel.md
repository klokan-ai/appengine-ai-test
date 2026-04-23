## 2026-04-23 - CSRF Protection Implementation
**Vulnerability:** Missing CSRF protection on POST routes, allowing potential unauthorized task creation.
**Learning:** Cloud Task webhooks must be explicitly exempted from global CSRF protection as they are not initiated by browser sessions.
**Prevention:** Always use Flask-WTF for global CSRF protection and identify machine-to-machine endpoints for exemption.
