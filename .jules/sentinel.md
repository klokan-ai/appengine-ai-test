## 2026-06-06 - Broken Authentication on Task Creation
**Vulnerability:** The `/tasks/create` endpoint was accessible without any authentication, allowing anyone to trigger Cloud Tasks and log activity to Datastore.
**Learning:** Blueprint-level routes that perform mutations or trigger background jobs are often overlooked if the UI only shows the trigger to logged-in users. Backend verification of the session is strictly necessary.
**Prevention:** Always apply a session-checking decorator (like `@login_required`) to any route that performs write operations or triggers services, even if the frontend button is conditionally rendered.
