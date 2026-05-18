## 2025-05-14 - Missing Authentication on Task Creation
**Vulnerability:** The `/tasks/create` endpoint was publicly accessible via POST, allowing unauthenticated users to trigger background tasks and log activities to Datastore.
**Learning:** Even if the UI (templates) hides the button for unauthenticated users, the backend routes must still enforce session checks to prevent direct API exploitation.
**Prevention:** Always verify `session.get("user")` or use an authentication decorator on all routes that perform mutations or resource-intensive operations.

## 2025-05-14 - Unprotected Task Worker Endpoint
**Vulnerability:** The `/tasks/worker` endpoint could be triggered by anyone with the URL, potentially leading to unauthorized execution of background processing logic.
**Learning:** Cloud Tasks worker endpoints on App Engine should rely on platform-specific headers like `X-AppEngine-QueueName` which are guaranteed by the infrastructure to be authentic when the request is internal.
**Prevention:** Implement header-based verification for all internal worker/webhook endpoints that should only be accessible by trusted platform services.
