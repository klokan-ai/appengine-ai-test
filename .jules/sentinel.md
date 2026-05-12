## 2025-05-15 - Authentication Bypass on Task Creation Endpoint
**Vulnerability:** The `/tasks/create` POST endpoint lacked any session verification, allowing unauthenticated attackers to trigger background tasks and log arbitrary data to Datastore.
**Learning:** Hiding UI elements (like the "Trigger Cloud Task" button) based on session state is insufficient for security. Each route must independently verify the user's authentication and authorization status.
**Prevention:** Implement backend session checks (`if not session.get("user"): return ...`) for all non-public routes, especially those that perform state-changing operations.
