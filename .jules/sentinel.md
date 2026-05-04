## 2026-05-14 - Missing Authentication on Task Creation Endpoint
**Vulnerability:** The `/tasks/create` endpoint was accessible to any unauthenticated user via a POST request. An attacker could trigger arbitrary background tasks and spam the Datastore with logs, leading to potential resource exhaustion or increased costs.
**Learning:** Even if a feature is hidden in the UI behind an `if user` block, the backend route must still explicitly verify the user's session state. UI-level visibility is not a substitute for backend authorization.
**Prevention:** Always implement session-based or token-based authentication checks for every route that performs mutations or triggers side effects, regardless of its visibility in the frontend.
