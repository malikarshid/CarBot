# Security Policy for CarBot

## Supported Versions

Security updates and patches are actively maintained for the following release branch:

| Version | Supported | Status |
| :--- | :--- | :--- |
| **2.2.x** | ✅ Yes | Current Release Candidate |
| < 2.2.0 | ❌ No | Legacy Baseline |

---

## Reporting a Vulnerability

The CarBot engineering team takes security and user privacy seriously. If you discover a vulnerability or security flaw, please follow responsible disclosure practices:

1. **Do not create a public GitHub issue.**
2. Send a detailed vulnerability report privately to:
   - **Primary Contact:** Arshid Ahmad Malik (`malikarshid01430@gmail.com`)
3. Include the following details in your report:
   - Type of vulnerability (e.g. IDOR, SQL injection, XSS, rate-limiting bypass).
   - Step-by-step reproduction instructions or a minimal Proof of Concept (PoC).
   - Affected routes, files, or parameters.
   - Recommended remediation if known.
4. You will receive an initial acknowledgement within 48 hours, followed by updates on the fix and release timeline.

---

## Built-In Security Posture

CarBot implements multi-layered defensive controls:

1. **Authentication Rate Limiting:**
   - In-memory sliding-window limiter on `/api/auth/login` and `/api/auth/register` (max 15 requests per minute per IP), preventing credential stuffing and brute-force attacks.
2. **Strict IDOR Mitigation:**
   - Vehicle CRUD operations (`/api/cars/<id>`) and maintenance records (`/api/service-history`) verify car ownership against the authenticated session user.
   - Guest requests isolate unauthenticated records (`user_id IS NULL`) from registered users.
3. **Database Injection Protection:**
   - All SQLite queries use parameterized prepared statements (`?` parameters), preventing SQL injection.
4. **Hardened HTTP Headers:**
   - `X-Content-Type-Options: nosniff`
   - `X-Frame-Options: SAMEORIGIN`
   - `X-XSS-Protection: 1; mode=block`
   - `Referrer-Policy: strict-origin-when-cross-origin`
   - `SESSION_COOKIE_HTTPONLY: True`
   - `SESSION_COOKIE_SAMESITE: 'Lax'`
5. **No Secrets in Source Control:**
   - Secret keys and environment configurations are stored in `.env` (excluded by `.gitignore`).
   - `.env.example` provides non-sensitive template configurations for deployment.
