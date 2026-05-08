## 2025-05-15 - Missing Authentication on Task Creation Route
**Vulnerability:** The `/tasks/create` endpoint was accessible to unauthenticated users, allowing anyone to trigger Cloud Tasks and log activity in Datastore.
**Learning:** Mutation-performing routes (POST requests) that are conditionally shown in the UI must still have server-side authentication checks. UI-level visibility is not a security boundary.
**Prevention:** Always implement session-based authentication or API key checks for all non-public endpoints, especially those that perform state-changing operations.
