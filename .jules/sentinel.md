## 2026-04-07 - Missing CSRF protection and unauthorized task creation
**Vulnerability:** The application lacked Cross-Site Request Forgery (CSRF) protection on the task creation form, and the backend route `/tasks/create` did not verify if the request was made by an authenticated user.
**Learning:** Background task generation, especially when triggered via POST, must be both authenticated and protected against CSRF to prevent unauthorized resource usage and potential abuse.
**Prevention:** Always use a CSRF protection middleware like `Flask-WTF` and implement session-based authentication checks on all non-idempotent endpoints.
