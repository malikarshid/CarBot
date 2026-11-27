# CarBot 2.4.0 — Testing & Quality Assurance Guide

**Document Version:** 2.4.0  
**Status:** Stable Release  
**Test Framework:** Pytest 8.x / 9.x  
**Passing Tests:** 80 / 80 (100% Pass Rate)  
**Execution Runtime:** ~16.5 seconds  

---

## 1. Test Suite Overview

CarBot incorporates a rigorous, comprehensive automated test suite consisting of **80 distinct test cases**:

```text
tests/
├── test_carbot.py                   # 56 Tests: Core functional, CRUD, telemetry, auth & catalog
├── test_contact_and_email.py        # 11 Tests: Contact endpoints, rate limiting & decoupled persistence
├── test_contact_security_audit.py   #  7 Tests: SQL injection, XSS evasion, honeypots & boundary checks
└── test_environment_and_security.py #  6 Tests: Environment fallback, secret strength & alias priorities
```

---

## 2. Test Execution Commands

### Full Regression Suite
```powershell
# 1. Bytecode Compilation Syntax Validation
.\venv\Scripts\python.exe -m compileall -q .

# 2. Pytest Execution with Verbose Output
.\venv\Scripts\python.exe -m pytest -v
```

### Targeted Module Testing
```powershell
# Run only contact and email service tests
.\venv\Scripts\python.exe -m pytest tests/test_contact_and_email.py -v

# Run only cybersecurity audit tests
.\venv\Scripts\python.exe -m pytest tests/test_contact_security_audit.py -v

# Run only environment loader and security tests
.\venv\Scripts\python.exe -m pytest tests/test_environment_and_security.py -v
```

---

## 3. Test Modules & Coverage Scope

### 3.1 `test_carbot.py` (56 Tests)
* **View Routes (10):** Validates HTTP 200 responses and render pipelines for homepage, dashboard, my-cars, models, product, workshop, performance, login, signup.
* **Authentication (3):** Tests user registration, successful login, incorrect password handling, session cookies.
* **Vehicle CRUD Lifecycle (3):** Tests adding vehicles, validation bounds, updating mileage/color, and deletion.
* **Physics Diagnostics (4):** Tests nominal conditions, overheat hazard alerts, input clamping, and non-TensorFlow fallback.
* **Chatbot Assistant (3):** Validates OBD-II code resolution (P0300, etc.), overheating guidance, and owner attribution.
* **Geospatial & Workshops (4):** Tests Haversine distance, city filtering, keyword matching, invalid coordinates handling.
* **Marketplace & Cart (7):** Tests parts listing, server-side price tamper verification, empty cart handling, and order creation.
* **Security & User Isolation (4):** Verifies guest users cannot modify registered user cars, and registered users cannot access another user's vehicles (IDOR protection).
* **Multi-Seller Parts (3):** Tests all 15 parts categories, offer price sorting, and vehicle compatibility checking.
* **Repair Estimator (2):** Tests labor hours, luxury brand multipliers, and regional location cost indexing.

### 3.2 `test_contact_and_email.py` (11 Tests)
* **Owner Public API:** Confirms Arshid Ahmad Malik metadata, ECE credentials, and WhatsApp link.
* **Contact Reasons:** Validates all 9 standard contact categories.
* **Validation & Schemas:** Tests field boundaries, email regex formatting, minimum lengths.
* **Rate Limiting:** Enforces 5 submissions per 10-minute window per IP (HTTP 429 on 6th request).
* **Decoupled Persistence:** Tests that simulation or auth failure strictly leaves `email_sent = 0` in SQLite.
* **Mocked SMTP Success:** Confirms genuine SMTP 250 acceptance updates `email_sent = 1` in SQLite.

### 3.3 `test_contact_security_audit.py` (7 Tests)
* **Empty & Malformed Payloads:** Rejects empty JSON objects and raw non-JSON payloads.
* **Boundary Validation:** Enforces character boundaries on names and messages.
* **SQL Injection (SQLi):** Tests `'; DROP TABLE contact_inquiries; --` injection strings; verifies parameterized queries preserve table integrity.
* **Cross-Site Scripting (XSS):** Confirms `<script>alert(1)</script>` tags are stored parameterized and escaped on output.
* **Honeypot Trap:** Verifies bot submissions populating `website_hp` receive fake 200 OK without database write.

### 3.4 `test_environment_and_security.py` (6 Tests)
* **Environment Fallback:** Tests loading precedence: OS env > `backend/.env` > root `.env`.
* **SMTP Aliases:** Validates `SMTP_*` aliases override `EMAIL_*` while maintaining backward compatibility.
* **Production Secret Enforcement:** Tests that when `FLASK_ENV=production`, insecure or short secrets halt the server.
* **URL Normalization:** Tests tolerance for diagnostic trailing strings or Windows backslashes in URL paths.

---

## 4. SMTP Mocking Strategy in Automated Tests

To prevent automated test suites from consuming Gmail SMTP quotas, generating spam flags, or transmitting repeated test notifications to the owner's inbox:
* Routine automated tests mock the SMTP transport layer using Pytest's `monkeypatch`.
* Mocked tests assert that the full application pipeline (rate limiter $\rightarrow$ input validator $\rightarrow$ database insertion $\rightarrow$ email service invocation $\rightarrow$ SQLite `email_sent` update $\rightarrow$ JSON response) executes accurately.
* Controlled live SMTP delivery testing is executed independently via verified diagnostic probes.
