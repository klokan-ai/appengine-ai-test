## 2026-06-12 - [Broken Authentication on Task Creation]
**Vulnerability:** The `/tasks/create` endpoint was publicly accessible, allowing any unauthenticated user to trigger background Cloud Tasks.
**Learning:** Even if the UI (Jinja templates) hides a button based on session state, the underlying API endpoint must still enforce authentication on the backend.
**Prevention:** Always apply session-based authentication decorators to any endpoint that performs state-changing operations or triggers background jobs.
