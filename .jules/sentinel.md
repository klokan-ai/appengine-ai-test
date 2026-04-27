## 2026-04-27 - Fix missing authentication on task creation
**Vulnerability:** The `/tasks/create` endpoint lacked authentication checks, allowing any unauthenticated user to trigger background tasks and log activities in the Datastore.
**Learning:** Even internal-facing or "functional" endpoints like task creation must have explicit authentication checks if they perform state-changing operations or resource-intensive tasks. Relying on frontend visibility for security is insufficient.
**Prevention:** Implement a decorator or a centralized middleware to enforce authentication across all sensitive routes. Always verify the user's session before processing POST requests.
