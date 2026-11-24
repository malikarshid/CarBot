# CarBot Cybersecurity Audit & Security Posture

**Platform Owner:** Arshid Ahmad Malik  
**Version:** 2.2.0  
**Security Level:** Production Hardened  

---

## 1. Vulnerability Assessment & Mitigation

### 1.1 Insecure Direct Object Reference (IDOR) Protection
- **Issue:** Multi-user environments risk unauthorized access or modification of vehicles, service histories, or quote requests.
- **Resolution:**
  - `cars`: All update and delete routes verify `user_id == session['user_id']`. Guests cannot delete or modify registered user vehicles.
  - `service_history`: Read, update, and delete operations join with `cars` table to ensure the requesting user owns the underlying vehicle.
  - `service_requests`: Unauthenticated guest sessions only receive unassigned requests (`user_id IS NULL`), preventing cross-user request disclosure.

### 1.2 Authentication & Brute-Force Rate Limiting
- **Password Security:** Salted PBKDF2:SHA256 password hashes generated via Werkzeug security primitives.
- **Brute-Force Defense:** In-memory sliding window rate limiter restricting authentication attempts to 15 requests per minute per IP address. Exceeded limits trigger HTTP 429 Too Many Requests.
- **Session Protection:** Flask signed sessions configured with `HttpOnly=True` and `SameSite=Lax`. Production mode supports `SESSION_COOKIE_SECURE=True`.

### 1.3 SQL Injection Defense
- 100% of database queries use parameterized prepared statements with positional `?` placeholders.
- No dynamic string concatenation is used in SQL query generation.

### 1.4 Cross-Site Scripting (XSS) Prevention
- Context-aware HTML entity sanitization implemented in frontend renderers (`escapeHtml()`).
- Markdown formatting explicitly sanitizes HTML before applying text formatting.

### 1.5 Price & Cart Tampering Protection
- Order placement endpoint (`POST /api/orders`) validates every item against the server-side catalog.
- Total payable amount is recalculated on the server (`Subtotal + Tax`), preventing client-side price manipulation.

### 1.6 Production Security Headers
Every HTTP response includes:
- `X-Content-Type-Options: nosniff`
- `X-Frame-Options: SAMEORIGIN`
- `X-XSS-Protection: 1; mode=block`
- `Referrer-Policy: strict-origin-when-cross-origin`
- `X-Platform: CarBot 2.2.0 by Arshid Ahmad Malik`

### 1.7 Secret Management
- `.gitignore` explicitly excludes `.env`, `*.env.*`, `.pytest_cache/`, `*.db`, and `*.log`.
- Sensitive credentials remain outside version control. `.env.example` provides safe placeholders.
