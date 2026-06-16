## 2026-06-16 - Broken Authentication on Task Creation
**Vulnerability:** The `/tasks/create` endpoint was accessible via POST request without any session-based authentication, allowing any unauthenticated client to trigger background tasks and log activities in the Datastore.
**Learning:** While the frontend correctly used Jinja2 conditional rendering to hide the "Trigger Cloud Task" form from unauthenticated users, the backend route lacked a corresponding check. Security at the UI level is not a substitute for backend authorization.
**Prevention:** Always implement backend session verification (e.g., using a decorator like `@login_required`) for any endpoint that performs state-changing operations or accesses sensitive resources, even if it is only "exposed" via an authenticated UI.
