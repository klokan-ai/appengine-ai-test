## 2026-05-21 - Securing Cloud Task Endpoints
**Vulnerability:** The `/tasks/create` endpoint was accessible to unauthenticated users, and the `/tasks/worker` endpoint could be triggered by any external POST request.
**Learning:** Even if the UI conditionally hides buttons, the underlying API endpoints must still enforce authentication. For Google Cloud Tasks, verifying the `X-AppEngine-QueueName` header is a simple way to ensure requests originate from the App Engine environment.
**Prevention:** Always implement backend session checks for any route that performs mutations or triggers background processing. Use infrastructure-specific headers or OIDC tokens to secure worker endpoints that are exposed publicly but intended for internal use.
