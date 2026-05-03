## 2026-05-03 - Sentinel Journal Initialized
**Vulnerability:** None yet.
**Learning:** Initializing the security journal for this project.
**Prevention:** Always keep a record of critical security findings.
## 2026-05-03 - Authentication missing on task creation
**Vulnerability:** The `/tasks/create` endpoint lacked a session check, allowing unauthenticated users to trigger Cloud Tasks.
**Learning:** UI-level visibility (conditional rendering) is not a substitute for backend authentication checks on mutation routes.
**Prevention:** Always verify session state on every blueprint route that performs actions, even if the UI hides the trigger.
