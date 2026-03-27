## 2024-05-15 - Securing Background Task Triggers and Response Headers

**Vulnerability:**
1. Background task creation (`/tasks/create`) was accessible to any visitor, allowing unauthorized resource consumption.
2. Background task processing (`/tasks/worker`) was publicly accessible, potentially allowing external parties to spoof task execution logs.
3. Missing standard security headers exposed the application to clickjacking and MIME-type sniffing.

**Learning:**
In Google App Engine with Cloud Tasks, internal worker endpoints should be protected by verifying the `X-Appengine-Queuename` header. This header is automatically added by App Engine for tasks in the queue and stripped from external requests, providing a reliable way to identify legitimate internal traffic.

**Prevention:**
- Always enforce authentication on endpoints that trigger resource-intensive or state-changing operations (like starting background jobs).
- Verify the `X-Appengine-Queuename` header on worker endpoints in GAE.
- Use global `after_request` hooks in Flask to consistently apply security headers like `X-Frame-Options` and `X-Content-Type-Options`.
