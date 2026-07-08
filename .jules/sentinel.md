## 2025-05-14 - Broken Authentication and Internal Endpoint Exposure in Cloud Tasks

**Vulnerability:** The `/tasks/create` endpoint was accessible without authentication, allowing any user to trigger background tasks. Additionally, the `/tasks/worker` endpoint was publicly accessible, allowing external entities to spoof task processing.

**Learning:** Relying solely on UI-level conditional rendering (e.g., hiding buttons in Jinja2) does not secure the underlying API endpoints. For App Engine Cloud Tasks, verifying the `X-AppEngine-QueueName` header is a reliable way to ensure requests originate from the internal Task Queue service, as App Engine strips this header from external requests.

**Prevention:** Always apply authentication decorators (like `@login_required`) to endpoints that perform actions. For internal worker endpoints, implement origin verification using platform-specific secure headers.
