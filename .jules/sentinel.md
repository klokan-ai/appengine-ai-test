## 2025-05-15 - Securing App Engine Cloud Tasks Worker Endpoints
**Vulnerability:** Unprotected background worker endpoints can be triggered by external actors, potentially causing unauthorized state changes or resource exhaustion.
**Learning:** Google App Engine automatically strips internal headers like `X-AppEngine-QueueName` from external requests. By verifying the presence of this header, we can ensure that a request originated from the Cloud Tasks service rather than an external attacker.
**Prevention:** Always verify `X-AppEngine-QueueName` or `X-CloudTasks-QueueName` on worker endpoints. Additionally, mutation endpoints (like task creation) must have session-based authentication even if the UI conditionally hides trigger elements.
