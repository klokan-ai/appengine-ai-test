# Sentinel Journal - Security Learnings

## 2026-04-22 - Authentication bypass on task creation
**Vulnerability:** The `/tasks/create` endpoint was accessible via POST without any authentication check, allowing any visitor to trigger background tasks and log activities to Datastore.
**Learning:** Blueprint-level routes that perform mutations (like task creation) often lack authentication if UI-level visibility (conditional rendering) is the only existing gate; backend verification of session state is required for each such route.
**Prevention:** Always implement backend session/auth checks for any endpoint that performs state changes or interacts with sensitive services (Datastore, Cloud Tasks), even if the UI hides the trigger for non-logged-in users.
