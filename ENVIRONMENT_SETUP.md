# CarBot Platform: Environment Setup Guide

**Owner & Platform Maintainer:** Arshid Ahmad Malik (`malikarshid01430@gmail.com`)  
**Profession:** Electronics and Communication (ECE) Engineer  
**Position:** Platform Owner & Lead Developer  
**Platform Version:** 2.3.0  
**Target Environment:** Local Development & Production  

---

## 1. Overview & Isolation Principles

CarBot uses standard environment configuration files (`.env`) supported by `python-dotenv`. To ensure strict repository and environment isolation:
- Never commit actual `.env` files containing live secrets, passwords, or SMTP keys.
- `.env` and `.env.local` are explicitly ignored by `.gitignore`.
- Three pre-configured templates are provided in the repository root:
  1. `.env.example`: General template showing all available configuration keys.
  2. `.env.development.example`: Tuned for local development (simulated email, debug mode, SQLite).
  3. `.env.production.example`: Tuned for hardened production environments (secure cookies, production WSGI, live SMTP).

---

## 2. Environment Variables Reference

| Variable | Type | Default Value | Description |
| :--- | :--- | :--- | :--- |
| `FLASK_ENV` | String | `production` | Execution mode (`development` or `production`). Enables auto-reloading and debug views when set to `development`. |
| `FLASK_DEBUG` | Boolean | `false` | Enables Werkzeug interactive debugger in development mode. |
| `SECRET_KEY` | String | *Built-in dev key* | Cryptographic salt used for Flask session cookie encryption and tampering defense. |
| `SESSION_COOKIE_SECURE` | Boolean | `false` | Requires HTTPS transport for session cookies. Set to `true` on production SSL/TLS domains. |
| `DATABASE_PATH` | String | `carbot.db` | Absolute or relative path to the SQLite persistence file. |
| `OWNER_NAME` | String | `Arshid Ahmad Malik` | Public display name of the platform creator and lead architect. |
| `OWNER_EMAIL` | String | `malikarshid01430@gmail.com` | Verified destination email address where inbound visitor inquiries are delivered. |
| `OWNER_MOBILE` | String | `+91-9682397579` | Verified phone / WhatsApp contact number displayed in the Connect With the Owner card. |
| `OWNER_PROFESSION` | String | `Electronics and Communication (ECE) Engineer` | Official profession of the platform owner. |
| `OWNER_POSITION` | String | `Platform Owner & Lead Developer` | Position title of the platform owner. |
| `EMAIL_HOST` | String | *Empty (Simulated)* | Transactional SMTP server hostname (e.g. `smtp.gmail.com`, `smtp.sendgrid.net`). |
| `EMAIL_PORT` | Integer | `587` | SMTP port (`587` for STARTTLS, `465` for SSL/TLS). |
| `EMAIL_USER` | String | *Empty* | Authenticated SMTP username or API user. |
| `EMAIL_PASSWORD` | String | *Empty* | Authenticated SMTP application password or API token. |
| `EMAIL_FROM` | String | `noreply@carbot.ai` | Sender email address appearing on outbound system notifications. |
| `EMAIL_SECURE` | Boolean | `true` | Enforces STARTTLS encryption when connecting over port 587. |
| `HOST` | String | `127.0.0.1` | Network interface binding (`0.0.0.0` for all interfaces or Docker containers). |
| `PORT` | Integer | `5000` | HTTP listening port for the Flask application. |

---

## 3. Quickstart: Setting Up Local Development

### Step 1: Copy Development Environment File
```powershell
# From C:\Project\Carbot_Main
Copy-Item .env.development.example -Destination .env
```

### Step 2: Customize Owner Information (Optional)
If running under custom credentials, open `.env` and adjust `OWNER_EMAIL` and `OWNER_MOBILE`.

### Step 3: Verify Environment Activation
```powershell
.\venv\Scripts\Activate.ps1
python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('Owner:', os.getenv('OWNER_NAME'), '| DB:', os.getenv('DATABASE_PATH'))"
```
Output:
```
Owner: Arshid Ahmad Malik | DB: carbot.db
```

---

## 4. Production Environment Configuration

In production (e.g. Linux VPS, Docker container, or cloud host):
1. Copy `.env.production.example` to `.env`:
   ```bash
   cp .env.production.example .env
   ```
2. Generate a secure 64-character secret key:
   ```bash
   python -c "import secrets; print(secrets.token_hex(32))"
   ```
3. Set `SECRET_KEY=<generated_value>`.
4. Configure live SMTP host and credentials (`EMAIL_HOST`, `EMAIL_USER`, `EMAIL_PASSWORD`).
5. Ensure `SESSION_COOKIE_SECURE=true` once your domain has an active SSL certificate (Let's Encrypt / Certbot).
