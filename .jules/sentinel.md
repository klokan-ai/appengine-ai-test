## 2026-05-25 - Blueprint-level Route Protection
**Vulnerability:** Mutation endpoints (like task creation) were unprotected by backend authentication, relying solely on UI-level visibility.
**Learning:** Even when the UI hides forms from unauthenticated users, the underlying API endpoints remain accessible. Backend verification is mandatory for all sensitive operations.
**Prevention:** Always implement session or token checks at the start of route handlers that perform actions or access private data.
