# Sentinel Journal

## 2026-06-11 - Broken Authentication on Task Creation
**Vulnerability:** The `/tasks/create` endpoint was accessible to any user (including anonymous ones) because it lacked backend session verification, even though the UI hid the trigger button.
**Learning:** Never rely on UI-level visibility for security. Direct API access or form submission can bypass client-side restrictions. Session state must be verified on the backend for every sensitive operation.
**Prevention:** Always use a `@login_required` decorator or similar session validation logic for routes that perform mutations or access sensitive resources.
