## 2026-06-22 - [Broken Authentication and Internal Worker Protection]
**Vulnerability:** The `/tasks/create` endpoint was accessible without authentication, and the `/tasks/worker` endpoint was exposed to the public internet.
**Learning:** Mutation endpoints (like task creation) must have backend session verification even if the UI conditionally hides the trigger elements. Additionally, App Engine background worker endpoints should verify internal headers like `X-AppEngine-QueueName` to prevent external invocation, as App Engine automatically strips these headers from external requests.
**Prevention:** Always apply authentication decorators to mutation routes and implement header-based source verification for internal-only background worker routes.
