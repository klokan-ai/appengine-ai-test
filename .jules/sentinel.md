# Sentinel Security Journal

## 2025-05-15 - Missing Backend Auth for Task Creation
**Vulnerability:** The `/tasks/create` endpoint was accessible via POST request without any authentication, even though the frontend only displayed the trigger button to logged-in users.
**Learning:** Blueprint-level routes that perform mutations or trigger background jobs often lack server-side authentication if the developer relies solely on conditional rendering in the UI for access control.
**Prevention:** Always verify the session state or authorization headers at the beginning of any route that performs an action, regardless of whether the UI makes it "visible" to the user.
