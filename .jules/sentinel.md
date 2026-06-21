## 2025-05-14 - [Broken Authentication and Public Worker Endpoint]
**Vulnerability:** The `/tasks/create` endpoint lacked session verification, allowing unauthenticated users to trigger background tasks. Additionally, the `/tasks/worker` endpoint was publicly accessible.
**Learning:** UI-level conditional rendering (hiding buttons) is not security. Mutation endpoints must always verify the session on the backend. For GAE workers, relying on internal-only headers like `X-AppEngine-QueueName` is an effective way to prevent external access.
**Prevention:** Always apply authentication decorators to endpoints that modify state or trigger actions. Use infrastructure-specific headers to restrict access to internal service-to-service endpoints.
