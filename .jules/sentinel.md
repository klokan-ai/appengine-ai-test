## 2026-04-06 - Improper CSRF Protection for Webhooks
**Vulnerability:** Global CSRF protection was missing, and once enabled, it could block legitimate webhooks (e.g., Cloud Tasks).
**Learning:** Webhook endpoints (like /tasks/worker) that are called by external services without session cookies must be explicitly exempted from CSRF protection when using Flask-WTF.
**Prevention:** Always use `csrf.exempt()` for webhook routes and ensure all user-facing POST forms include the `csrf_token()`.
