# Sentinel Journal - Security Learnings

This journal documents critical security findings and learnings for this project.

## 2025-05-14 - [Initial Scan]
**Vulnerability:** Missing authentication on `/tasks/create` endpoint.
**Learning:** Even if the UI hides a button, the backend endpoint must still enforce authentication.
**Prevention:** Always apply authentication decorators to endpoints that perform actions or access sensitive data.
