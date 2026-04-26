# Sentinel's Security Journal 🛡️

This journal contains critical security learnings and patterns discovered during the protection of this codebase.

## 2026-04-26 - OAuth2 Audience Validation and Session Security Enhancement

**Vulnerability:**
1. Missing authentication check on `/tasks/create`: Any client could trigger task creation by sending a POST request.
2. Insecure OAuth2 token verification: `verify_oauth2_token` was called without the `audience` parameter, potentially allowing tokens issued for other applications to be accepted.
3. Default session cookie settings: Lack of `HTTPOnly`, `Secure` (in production), and `SameSite` flags.

**Learning:**
OAuth2 token verification should always include the `audience` check to ensure the token is intended for the specific application. Additionally, critical endpoints should always have explicit authentication checks, and session cookies should be hardened by default.

**Prevention:**
Always validate the `audience` in OAuth flows. Implement centralized authentication middleware or decorators for sensitive routes. Ensure session security flags are correctly configured in the application factory.
