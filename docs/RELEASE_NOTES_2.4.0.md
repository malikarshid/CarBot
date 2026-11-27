# CarBot 2.4.0 — Official Stable Release Notes

**Release Name:** CarBot 2.4.0 — Stable Contact Owner Email Delivery  
**Release Date:** 27 November 2026  
**Release Type:** Stable Production Release  
**Platform Owner:** Arshid Ahmad Malik  
**Maintainer:** Electronics and Communication (ECE) Engineer  
**Commit Message:** `CarBot 2.4.0 - Stable Contact Owner Email Delivery`  

---

## 1. Executive Summary

CarBot Version **2.4.0** marks a major milestone in the platform's stability, security, and external integration readiness. The primary focus of this release is closing the external SMTP verification gap, eliminating misleading frontend success indications, establishing decoupled database persistence, normalizing Google App Passwords, and expanding the automated regression suite to 80 passing tests.

---

## 2. Key Release Highlights

### 2.1 Verified End-to-End Gmail SMTP Delivery
* Diagnosed low-level socket disconnection to Google's anti-brute-force defense mechanism during bad credential evaluations.
* Implemented RFC-3207 compliant STARTTLS handshakes on `smtp.gmail.com:587`.
* Verified genuine end-to-end delivery directly to the platform owner mailbox (`malikarshid01430@gmail.com`) with Google SMTP returning status `250 2.0.0 OK (Accepted for delivery)`.

### 2.2 Decoupled SQLite Persistence (Zero Message Loss)
* Inbound inquiries are guaranteed committed to SQLite (`contact_inquiries` table) with `email_sent = 0` **before** attempting network dispatch.
* The database flag is strictly updated to `email_sent = 1` **only** upon confirmed SMTP acceptance.
* If external network connectivity or email credentials fail, the visitor's message is preserved intact in SQLite for direct platform review by the owner.

### 2.3 Strict Truthful Frontend Status Reporting
* Eliminated false generic success banners.
* The frontend JavaScript engine (`static/js/carbot-core.js`) now enforces strict conditional branches:
  * **Verified Delivery (`email_delivered: true`):** Green badge confirming inquiry was saved and forwarded directly to the owner.
  * **Saved But Pending (`email_delivered: false`):** Amber badge confirming inquiry is stored in the database while email dispatch is pending.
  * **Validation / Network Error:** Red banner with sanitized error description.

### 2.4 Google App Password Normalization & Log Sanitization
* Automated whitespace trimming and space-stripping for 16-character Google App Passwords (`xxxx xxxx xxxx xxxx` $\rightarrow$ `xxxxxxxxxxxxxxxx`).
* Added `_sanitize_error_message()` filter redacting raw and normalized passwords from all logs and error objects.

### 2.5 Automated Regression Suite (80 Passing Tests)
* Expanded test coverage across four test suites:
  * `tests/test_carbot.py`: 56 core functional and CRUD tests.
  * `tests/test_contact_and_email.py`: 11 contact, rate limiting, and persistence tests.
  * `tests/test_contact_security_audit.py`: 7 cybersecurity injection and honeypot tests.
  * `tests/test_environment_and_security.py`: 6 environment loader and secret enforcement tests.
* Full test suite runs in under 17 seconds with 100% pass rate.

---

## 3. Detailed Component Changelog

### `app.py`
* Added `/api/contact` controller enforcing sliding-window rate limiting (5 req / 10 min).
* Implemented decoupled inquiry persistence (`save_contact_inquiry` with `email_sent=0`).
* Added strict boolean verification of `email_delivered` from SMTP service result.
* Implemented URL path normalization for diagnostic tolerance.

### `services/email_service.py`
* Implemented 8-stage SMTP transaction state machine with safe stage-by-stage diagnostic logging.
* Added dynamic environment resolution loading `backend/.env` if credentials are unpopulated.
* Implemented Google App Password space normalization and credential redacting.

### `static/js/carbot-core.js`
* Added `submitOwnerContact()` form submission handler.
* Strictly conditioned "forwarded directly to owner" message on `data.email_delivered === true`.
* Added animated telemetry counter and scroll reveal engines (`initCounters`).
* Added keyboard shortcut handling (ESC key to dismiss modals/drawers).

### `tests/`
* Mocked SMTP in routine regression tests using `monkeypatch` to prevent quota exhaustion and spamming during CI/CD.
* Added tests validating simulation states strictly retain `email_sent = 0` in SQLite.
* Added tests confirming genuine SMTP 250 acceptance updates `email_sent = 1`.

---

## 4. Verification & Validation Metrics

| Quality Gate | Requirement | Measured Result | Evaluation |
|---|---|---|---|
| Bytecode Compilation | `python -m compileall -q .` | Exit Code 0 | **PASS** |
| Automated Pytest Suite | `python -m pytest -v` | 80 passed / 0 failed (16.55s) | **PASS** |
| Database Integrity | `PRAGMA integrity_check;` | `[('ok',)]` | **PASS** |
| Foreign Key Integrity | `PRAGMA foreign_key_check;` | `[]` (0 violations) | **PASS** |
| Secret Leakage Audit | Tracked file credential scan | 0 exposed secrets | **PASS** |
| Live SMTP Delivery | Delivery to owner mailbox | `250 2.0.0 OK (Accepted)` | **PASS** |

---

## 5. Upgrade & Migration Instructions

1. Pull or extract CarBot 2.4.0 into your deployment directory.
2. Activate your virtual environment and install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
3. Copy and configure backend environment:
   ```powershell
   Copy-Item backend\.env.example backend\.env
   ```
4. Verify database schema:
   ```powershell
   python -c "import database; database.init_db(); print('Database verified.')"
   ```
5. Launch the platform:
   ```powershell
   python app.py
   ```
