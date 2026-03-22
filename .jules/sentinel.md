## 2026-03-05 - [CSRF Protection in GAE/Cloud Tasks Stack]
**Vulnerability:** Missing CSRF protection on POST endpoints.
**Learning:** In a Flask application using Google Cloud Tasks, global CSRF protection (like CSRFProtect) will block incoming requests from Cloud Tasks since they don't have a CSRF token.
**Prevention:** Use `@csrf.exempt` on endpoints that are called by automated services or external webhooks (like Cloud Tasks workers) while maintaining protection on all user-facing POST forms. Also, use an `extensions.py` file to avoid circular imports between the app factory and blueprints that need to use the `csrf` object for exemptions.
