## 2026-04-17 - Securing Cloud Tasks and OAuth
**Vulnerability:** Missing CSRF protection on user actions, lack of server-side authorization on background task creation, and incomplete OAuth2 token verification.
**Learning:** Global CSRF protection in Flask (via Flask-WTF) requires explicit exemptions for webhooks like Cloud Tasks. Server-side authorization must be enforced even if the UI hides actions. OAuth2 ID tokens should always be verified against the specific Client ID (audience) to prevent token substitution attacks.
**Prevention:** Use `CSRFProtect.exempt()` for internal webhooks. Always check session state in POST handlers. Pass `audience` to `verify_oauth2_token`. Configure secure cookie flags (HttpOnly, Secure, SameSite) to mitigate XSS and CSRF risks.
