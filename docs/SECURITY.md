# CarBot 2.4.0 — Security & Cybersecurity Architecture

**Document Version:** 2.4.0  
**Status:** Stable Release  
**Platform Owner:** Arshid Ahmad Malik (Electronics and Communication Engineer)  

---

## 1. Security Architecture & Threat Defense Matrix

CarBot integrates defense-in-depth across multiple application boundaries:

```mermaid
flowchart TD
    Inbound[Inbound HTTP Client] --> RateLimit{Sliding Window Rate Limit}
    RateLimit -->|Exceeded| Drop429[HTTP 429 Rate Limit Exceeded]
    RateLimit -->|Within Limit| Honeypot{Honeypot Trap Empty?}
    
    Honeypot -->|Populated| BotTrap[Silent Drop: Fake 200 OK without DB Write]
    Honeypot -->|Empty| SchemaValidate{Regex Schema Validation}
    
    SchemaValidate -->|Malformed / Script Tag| Reject400[HTTP 400 Bad Request]
    SchemaValidate -->|Clean Payload| Parameterize[SQLite Parameterized Query Execution]
    
    Parameterize --> CommitDB[(carbot.db - Parameterized Insert)]
    CommitDB --> SanitizeLog[Error & Debug Log Credential Masking]
```

---

## 2. Threat Mitigations & Controls

| Threat Category | Attack Vector | CarBot Defense Implementation |
|---|---|---|
| **SQL Injection (SQLi)** | Malicious SQL syntax in inquiry or vehicle fields (e.g. `'; DROP TABLE...`) | Strict SQLite parameterized binding (`cursor.execute(sql, (params,))`). Zero string interpolation. Verified by automated security test suite. |
| **Cross-Site Scripting (XSS)**| Injected HTML/JavaScript tags in visitor name or message (`<script>alert(1)</script>`) | Frontend entity escaping via `escapeHtml()` helper prior to DOM insertion; input length constraints; server-side regex validation. |
| **Spam / Bot Submissions** | Automated scrapers submitting commercial spam | Invisible CSS honeypot field (`website_hp`). If populated, returns simulated success without writing to database. |
| **Denial of Service (DoS)** | Automated brute-force POST flooding | In-memory sliding-window IP rate limiter: max 5 contact submissions per 10 minutes per IP; max 15 auth attempts per minute per IP. |
| **Insecure Direct Object Reference (IDOR)** | Authenticated user modifying or deleting another user's car or service history | Ownership verification: every update/delete checks `WHERE id = ? AND user_id = ?`. Unauthorized requests return 403 or 404. |
| **Credential & Secret Leakage** | Leaking App Passwords or session keys in logs or git commits | `backend/.env` is strictly Git-ignored; `_sanitize_error_message()` redacts passwords from all log strings; production `SECRET_KEY` enforces $\ge 32$ chars. |

---

## 3. Secret Management & `.gitignore` Architecture

### Segregation of Environments
1. **`backend/.env` (PRIVATE):** Excluded from Git. Stores live production credentials (`SMTP_PASSWORD`, `SECRET_KEY`).
2. **`backend/.env.example` (PUBLIC):** Tracked in Git. Contains placeholder values and documented schemas only.

### Git Ignore Manifest
```gitignore
# Environment variables and secrets
.env
.env.*
.env.local
backend/.env
frontend/.env
!*.env.example
!backend/.env.example

# Databases
*.db
*.sqlite
*.sqlite3

# Cache and profiles
__pycache__/
.pytest_cache/
.chrome-debug/
.chrome_debug_profile/
.edge_profile/
```

---

## 4. Production Deployment Hardening Checklist

When transitioning from local development to a public production domain:
- [ ] Set `FLASK_ENV=production` in `backend/.env`.
- [ ] Generate a 64-character random hexadecimal secret via `python -c "import secrets; print(secrets.token_hex(32))"` and assign to `SECRET_KEY`.
- [ ] Set `SESSION_COOKIE_SECURE=true` to enforce transmission over HTTPS only.
- [ ] Deploy behind an Nginx or Cloudflare reverse proxy with TLS 1.3 and HSTS (`Strict-Transport-Security`).
- [ ] Ensure SQLite database file (`carbot.db`) permissions are restricted (`chmod 600 carbot.db` on Linux).
