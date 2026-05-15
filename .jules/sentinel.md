## 2025-05-15 - Broken Authentication on Mutation Route
**Vulnerability:** The `/tasks/create` endpoint allowed unauthenticated users to trigger Cloud Task creation and log entries in Datastore.
**Learning:** Even if the frontend hides the trigger (e.g., using `{% if user %}` in Jinja), the backend route must explicitly verify the session state to prevent direct exploitation via crafted requests.
**Prevention:** Always implement session-based or token-based authentication checks on any route that performs state-changing operations or triggers background jobs.
