## 2026-04-15 - Missing CSRF and Authentication on Task Creation
**Vulnerability:** The `/tasks/create` endpoint was accessible via unauthenticated POST requests and lacked CSRF protection, allowing any visitor (or malicious site via CSRF) to trigger Cloud Tasks and incur costs or manipulate Datastore.
**Learning:** Default Flask setups without `Flask-WTF` do not include CSRF protection. Background task triggers are often overlooked for authentication if they don't explicitly handle "user" data, but they still represent a resource that should be protected.
**Prevention:** Always use `Flask-WTF` for CSRF protection on POST forms and enforce session checks on all non-public endpoints.
