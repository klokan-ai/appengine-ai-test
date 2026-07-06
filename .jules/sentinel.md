## 2026-07-06 - [Securing Cloud Tasks Endpoints]
**Vulnerability:** The `/tasks/create` endpoint lacked session-based authentication, and the `/tasks/worker` endpoint lacked origin verification.
**Learning:** Mutation endpoints (like task creation) require backend session verification even if the UI conditionally hides trigger elements. Internal worker endpoints should verify headers like `X-AppEngine-QueueName` which are automatically stripped from external requests by App Engine.
**Prevention:** Always apply authentication decorators to mutation routes and verify internal headers for background worker endpoints.
