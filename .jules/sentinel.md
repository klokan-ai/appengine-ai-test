## 2025-05-14 - Broken Authentication on Task Creation and Unprotected Worker Endpoint
**Vulnerability:** The `/tasks/create` endpoint lacked server-side authentication, and the `/tasks/worker` endpoint was publicly accessible without origin verification.
**Learning:** Hiding UI elements for unauthenticated users is insufficient; backend endpoints must independently verify authentication. Cloud Tasks/App Engine workers require header-based origin verification to prevent external spoofing of background jobs.
**Prevention:** Enforce authentication on all mutation routes using decorators. Verify `X-AppEngine-QueueName` or `X-CloudTasks-QueueName` for internal task worker endpoints.
