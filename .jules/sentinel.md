# Sentinel Journal

## 2026-06-10 - Authentication bypass on task creation
**Vulnerability:** The `/tasks/create` endpoint lacked any authentication checks, allowing anyone to trigger Cloud Tasks and log activity to Datastore.
**Learning:** Blueprint routes that perform actions should always be verified for session state, even if the UI conditionally hides the trigger.
**Prevention:** Use a `login_required` decorator for all mutation endpoints.
