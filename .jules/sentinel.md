## 2026-05-31 - Task Management Security Hardening
**Vulnerability:** The `/tasks/create` endpoint was accessible to unauthenticated users, allowing anyone to trigger background tasks. Additionally, the `/tasks/worker` endpoint lacked origin verification, making it vulnerable to unauthorized direct calls.
**Learning:** In Google App Engine Standard, checking for the `X-AppEngine-QueueName` header is a reliable way to verify that a request originates from the Cloud Tasks service, as this header is stripped from external requests.
**Prevention:** Always enforce session-based authentication for mutation endpoints (POST/PUT/DELETE) and use platform-specific headers to verify the source of internal worker requests.
