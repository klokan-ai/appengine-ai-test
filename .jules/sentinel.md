## 2025-05-15 - [Broken Authentication and Origin Verification]
**Vulnerability:** The `/tasks/create` endpoint lacked session verification, allowing unauthenticated users to trigger background tasks. The `/tasks/worker` endpoint lacked origin verification, allowing external requests to trigger worker logic.
**Learning:** Mutation endpoints must have backend session verification even if the UI conditionally hides trigger elements. Internal worker endpoints must verify Google-specific headers (`X-AppEngine-QueueName`) which are automatically stripped from external requests by Google App Engine.
**Prevention:** Use a `login_required` decorator for all user-facing mutation routes. Verify internal headers for all background worker endpoints to ensure they originate from the intended service.
