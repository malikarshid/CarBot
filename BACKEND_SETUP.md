# CarBot Platform: Backend Setup Guide

**Owner & Platform Maintainer:** Arshid Ahmad Malik (`malikarshid01430@gmail.com`)  
**Profession:** Electronics and Communication (ECE) Engineer  
**Position:** Platform Owner & Lead Developer  
**Platform Version:** 2.3.0  
**Backend Framework:** Python 3.10+ / Flask 3.1.3 / Werkzeug 3.1.9  

---

## 1. Backend Architecture

The CarBot backend is an event-driven, service-oriented modular WSGI application built with Python and Flask. It avoids monolithic bloat by decomposing automotive capabilities into specialized domain modules:

```
app.py (Main Router & Middleware)
 ├── database.py              (Persistence, Connection Context, Schema Migrations)
 ├── engine_diagnostics.py    (Dual-Inference Mechanical & Machine Learning Diagnostics)
 ├── chatbot_service.py       (Automotive Knowledge Base & Rule-Based Expert Engine)
 ├── catalog_data.py          (15-Category Catalog & 19-Specialty Service Providers)
 └── services/
      ├── email_service.py    (SMTP & Transactional Inbound Notification Engine)
      ├── geospatial_service.py (Haversine Proximity, Radius Filters & Nominatim Geocoding)
      ├── pricing_service.py  (Multi-Seller True Payable Cost & Sorting Algorithms)
      └── repair_estimator.py (Industry Standard Labor & Parts Estimator)
```

---

## 2. Key Backend Features & Middleware

### 2.1 Security Headers & Telemetry Tracking
Every HTTP response processed by `app.py` passes through `apply_security_headers_and_metrics`:
- `X-Content-Type-Options: nosniff` (prevents MIME type sniffing)
- `X-Frame-Options: SAMEORIGIN` (prevents clickjacking attacks)
- `X-XSS-Protection: 1; mode=block` (cross-site scripting mitigation)
- `Referrer-Policy: strict-origin-when-cross-origin`
- `X-Platform: CarBot 2.3.0 by Arshid Ahmad Malik`
- `X-Response-Time-Ms`: High-resolution microsecond latency tracking.

### 2.2 Sliding Window Rate Limiting
- **Authentication Routes (`/api/auth/*`):** Defends against brute-force attacks by restricting clients to 15 attempts per 60-second window.
- **Contact Route (`/api/contact`):** Defends against spam flooding by restricting submissions to 5 requests per 10-minute window per IP.

### 2.3 Honeypot Anti-Spam Defense
The contact submission pipeline includes an invisible form field (`website_hp`). If an automated bot populates this field, the backend returns simulated success without storing or dispatching spam.

---

## 3. Installation & Local Development Commands

### 3.1 Prerequisites
- Python 3.10, 3.11, 3.12, 3.13, or 3.14
- PowerShell (Windows) or Bash (macOS/Linux)

### 3.2 Setting Up the Virtual Environment
```powershell
cd C:\Project\Carbot_Main

# Create virtual environment if not present
python -m venv venv

# Activate on Windows PowerShell
.\venv\Scripts\Activate.ps1

# Upgrade package manager
python -m pip install --upgrade pip

# Install runtime dependencies
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

### 3.3 Starting the Development Server
```powershell
# Starts the server on http://127.0.0.1:5000
python app.py
```

### 3.4 Running Production WSGI Server (Gunicorn)
On Linux/macOS or production environments:
```bash
gunicorn --workers 4 --bind 0.0.0.0:5000 --timeout 60 app:app
```
Or via the pre-configured Procfile:
```bash
web: gunicorn app:app
```

---

## 4. Running Backend Tests

CarBot contains 64 comprehensive automated tests covering routes, authentication, telemetry, diagnostics, shopping cart tamper protection, IDOR isolation, workshop geocoding, owner contact validation, and email dispatch:

```powershell
# Run full automated test suite
.\venv\Scripts\python -m pytest -v

# Run targeted contact and email tests
.\venv\Scripts\python -m pytest tests/test_contact_and_email.py -v

# Verify clean Python compilation
.\venv\Scripts\python -m compileall -q .
```
All 64 tests execute in an isolated temporary database (`test_carbot.db`) without modifying production user data.
