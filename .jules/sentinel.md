## 2025-05-14 - [Broken Authentication on Task Creation]
**Vulnerability:** The `/tasks/create` endpoint was accessible without any authentication, allowing anyone to trigger Cloud Tasks.
**Learning:** Even if the frontend UI conditionally hides trigger elements based on authentication, mutation endpoints must still be secured on the backend.
**Prevention:** Always apply session-based or token-based authentication decorators to any endpoint that performs state changes or triggers background work.
