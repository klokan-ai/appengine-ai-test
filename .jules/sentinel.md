## 2026-04-05 - Flask CSRF Blueprint Exemption Pattern
**Vulnerability:** CSRF protection was missing for POST routes.
**Learning:** To avoid circular imports and ensure correct function referencing when using `Flask-WTF` with blueprints, define a CSRF exemption helper in the blueprint and call it from the app factory *after* registering the blueprint and *after* the target function is defined.
**Prevention:** Always use `csrf.exempt()` via a helper function from within the blueprint module to maintain clean architecture.
