## 2026-02-27 - Global CSRF Protection Implementation
**Vulnerability:** The application was missing Cross-Site Request Forgery (CSRF) protection on POST routes, specifically `/tasks/create`, allowing potentially malicious websites to trigger background tasks on behalf of authenticated users.
**Learning:** Flask applications do not have built-in CSRF protection by default. Using `Flask-WTF`'s `CSRFProtect` is the standard way to provide global protection, but care must be taken to exempt automated webhooks like Cloud Tasks workers.
**Prevention:** Always initialize `CSRFProtect` in the app factory and ensure all POST forms in Jinja2 templates include `{{ csrf_token() }}`.

## 2026-02-27 - Broken Access Control in Task Creation
**Vulnerability:** The `/tasks/create` endpoint did not check if a user was authenticated before initiating a Cloud Task, allowing any anonymous visitor to trigger backend processes.
**Learning:** Even if a UI element is hidden behind an authentication check (like in `index.html`), the underlying API endpoint must still enforce authentication and authorization.
**Prevention:** Implement session-based authentication checks (e.g., `if not session.get("user"): abort(401)`) at the beginning of sensitive route handlers.
