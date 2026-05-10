## 2026-05-10 - Authentication bypass on task creation
**Vulnerability:** The `/tasks/create` endpoint allowed unauthenticated users to trigger background tasks and log activity in Datastore, as it lacked a session check.
**Learning:** Blueprint-level routes that perform mutations (like task creation) often lack authentication if UI-level visibility (conditional rendering) is the only existing gate. Backend verification of session state is required for each such route.
**Prevention:** Always verify the user session in any route that performs side effects, even if the UI hide the trigger button from guest users.
