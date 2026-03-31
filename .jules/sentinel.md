# Sentinel Journal 🛡️

## 2026-03-31 - Initial Security Audit
**Vulnerability:** Authentication bypass on `/tasks/create`. Any user could trigger background tasks without being logged in.
**Learning:** The UI-level restriction (hiding the button) was not enforced at the API/endpoint level.
**Prevention:** Always implement server-side session checks for all state-changing endpoints, regardless of UI visibility.

**Vulnerability:** Missing CSRF protection on the task creation form.
**Learning:** The application used standard HTML forms without any CSRF tokens or middleware.
**Prevention:** Use a standard security library like Flask-WTF to enforce CSRF protection globally across all POST/PUT/DELETE requests.
