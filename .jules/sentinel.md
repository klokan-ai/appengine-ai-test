## 2025-05-14 - Broken Authentication on Task Creation
**Vulnerability:** The `/tasks/create` endpoint was accessible to any user (authenticated or not) via a POST request, allowing unauthorized triggering of Cloud Tasks.
**Learning:** While the frontend used conditional rendering to hide the button from anonymous users, the backend route lacked a corresponding session check, leaving it exposed to direct API calls.
**Prevention:** Always implement backend session/authentication verification for any route that performs mutations or sensitive actions, regardless of frontend visibility logic.
