# Sentinel Security Journal

## 2025-05-15 - Improper Authentication on Task Creation
**Vulnerability:** The `/tasks/create` endpoint was accessible to any client via POST request, regardless of whether they were logged in. The frontend only hid the button for unauthenticated users, but didn't protect the API route itself.
**Learning:** UI-level access control is not security. Every route that performs a state change or triggers a resource-intensive operation (like a Cloud Task) must verify the session or authentication token on the backend.
**Prevention:** Implement session checks (e.g., `if not session.get("user"): return 401`) in all state-mutating blueprint routes.

## 2025-05-15 - Unprotected Task Worker Endpoint
**Vulnerability:** The `/tasks/worker` endpoint was exposed and could be triggered by any external caller. This could lead to unauthorized logging or processing if an attacker discovered the URL.
**Learning:** App Engine provides internal security headers for Cloud Tasks. The `X-AppEngine-QueueName` header is added by App Engine when a task is delivered to a service in the same project.
**Prevention:** Verify the presence of the `X-AppEngine-QueueName` header in all routes intended solely for Cloud Tasks workers to ensure requests originate from the trusted task queue.
