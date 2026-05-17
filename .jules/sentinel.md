## 2025-05-15 - Missing Authentication and Source Verification in Cloud Tasks
**Vulnerability:** The `/tasks/create` endpoint was accessible to unauthenticated users, and the `/tasks/worker` endpoint could be triggered by any external POST request.
**Learning:** UI-level visibility gates (like checking for a user session in Jinja2) are insufficient for securing backend mutation routes. Additionally, endpoints intended for internal services (like Cloud Tasks) must explicitly verify the request source.
**Prevention:** Always implement session-based authentication checks on all mutation endpoints. For App Engine Cloud Tasks, use the `X-AppEngine-QueueName` header as a reliable verification mechanism, as Google strips this header from external requests.
