# Sentinel Security Journal

This journal tracks critical security learnings, vulnerability patterns, and reusable security solutions found in this codebase.

---
## 2026-05-06 - Missing Authentication on Task Creation
**Vulnerability:** The `/tasks/create` endpoint was accessible to any client without authentication, allowing unauthorized users to trigger background tasks.
**Learning:** Blueprint-level routes that perform actions (mutations) often lack authentication if the UI only gates access through conditional rendering.
**Prevention:** Always verify session state or authorization tokens at the backend for every route that performs an action, regardless of UI visibility.
