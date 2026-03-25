## 2026-03-25 - [Cloud Tasks Endpoint Security]
**Vulnerability:** The `/tasks/worker` endpoint was publicly accessible and lacked verification that the request originated from Google Cloud Tasks. This could allow unauthorized users to trigger task processing logic.
**Learning:** Google App Engine automatically strips the `X-Appengine-Queuename` header from external requests. If this header is present in the application, it can be trusted as coming from Cloud Tasks.
**Prevention:** Always verify the presence of the `X-Appengine-Queuename` header on worker endpoints in GAE to ensure they are only triggered by the task queue.

## 2026-03-25 - [Unauthorized Task Generation]
**Vulnerability:** The `/tasks/create` endpoint did not check for an authenticated user session, allowing any visitor (or bot) to enqueue tasks and potentially incur costs or cause resource exhaustion.
**Learning:** Even internal-facing utility endpoints should have session-based authentication if they trigger background work.
**Prevention:** Enforce `session.get("user")` checks on all endpoints that perform state-changing or resource-intensive operations.
