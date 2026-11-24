# CarBot - Smart Automotive Assistant & Demonstration Marketplace

**Current Maintainer & Engineer:** Arshid Ahmad Malik (`malikarshid01430@gmail.com`)  
**Project Foundation:** Modified and maintained by Arshid Ahmad Malik based on original project foundations developed by the original rights holder.  
**Version:** 2.2.0 (Release Candidate 1)  
**Technology Stack:** Python 3.10+, Flask, SQLite 3, HTML5, CSS3, JavaScript (ES6+), Leaflet.js, Three.js  
**Automated Test Suite:** 56/56 Tests Passing (100% Pass Rate in isolated test suite)  
**License:** CarBot Platform Software License (See [LICENSE](file:///c:/Project/Carbot_Main/LICENSE) & [THIRD_PARTY_NOTICES.md](file:///c:/Project/Carbot_Main/THIRD_PARTY_NOTICES.md))  

---

## 1. Executive Summary

CarBot is an automotive management, diagnostic, and demonstration marketplace platform. It combines automotive telemetry evaluation, digital fleet management, a 15-category spare parts catalog with compatibility verification, multi-seller offer comparisons, interactive workshop and emergency service mapping across 19 specialties, transparent repair cost estimation, and quote request workflows.

The application foundation originated from an upstream development baseline and has been substantially modified, audited, refactored, and maintained by **Arshid Ahmad Malik** for release 2.2.0.

---

## 2. Modules & Tested Functionality

### 2.1 Engine Health Telemetry & Diagnostics
- Evaluates real-time engine vitals: Engine RPM, Coolant Temperature, Oil Level, and Vehicle Mileage.
- Dual-inference pipeline: Attempts neural network inference via model files (`models/engine_health_model.h5`), transitioning seamlessly to calibrated mechanical physics heuristics when running in lightweight environments without TensorFlow.
- Outputs diagnostic status (`Good`, `Warning`, `Danger`), factor breakdown, compound risk warnings, and actionable maintenance guidance.

### 2.2 Digital Vehicle Garage & Service History
- Multi-car garage management backed by an SQLite database.
- Tracks vehicle specifications: Make, Model, Year, Engine, Color, License Plate, and Notes.
- Enforces user isolation: registered user vehicles and maintenance history records cannot be viewed, altered, or deleted by unauthorized sessions or guest users.
- Digital service book supports logging, viewing, updating (`PUT`), and deleting (`DELETE`) maintenance records.

### 2.3 Demonstration Spare-Parts Marketplace & Price Comparison
- 15 automotive categories: Engine, Braking, Suspension & Steering, Electrical, Cooling, Transmission, Fuel & Air, HVAC, Body, Interior, Tyres & Wheels, Exhaust & Emissions, Lubricants & Maintenance, Accessories, and EV Components.
- Multi-seller offer evaluation computing true total payable cost:
  $$\text{Total Payable} = \text{Product Price} + \text{Delivery Fee} + \text{Applicable Tax}$$
- Alternative sorting by lowest total cost, value score, OEM genuine status, and fastest delivery.
- **Demonstration Notice:** Marketplace listings and seller offers are demonstration records and benchmark catalog entries; they do not represent live commercial vendor inventory.

### 2.4 Vehicle Compatibility & Fitment Workflow
- Compatibility engine verifying make, model, model year, and engine specifications.
- Four standardized fitment badges:
  - `Verified Fit`: Explicit vehicle model and year match.
  - `Universal Fit`: Standardized component across vehicles.
  - `Requires Verification`: Potential fitment mismatch; requires 17-character VIN verification.
  - `Incompatible`: Explicitly non-fitting component.

### 2.5 Location & Workshop Discovery (19 Specialties)
- Browser geolocation with manual city, locality, or PIN code fallback.
- OpenStreetMap Nominatim forward and reverse geocoding with 1-hour in-memory TTL caching.
- Proximity calculations via the Haversine formula with radius filtering (2 km, 5 km, 10 km, 25 km, 50 km).
- 19 automotive specialties: independent mechanics, brand dealerships, towing recovery, battery specialists, EV centers, tire vans, and inspection hubs.
- Interactive Leaflet.js map with custom categorized markers and one-click turn-by-turn navigation.
- **Provider Labeling:** Clearly distinguishes live OpenStreetMap search results from demonstration benchmark directory listings.

### 2.6 Transparent Repair Cost Estimator
- Itemized benchmark cost calculations covering parts, certified labor hours, consumables, diagnostic fees, regional taxes, and +/-15% uncertainty intervals.
- Luxury and powertrain complexity scaling for European luxury marques and high-voltage EVs.
- Clearly identified as indicative benchmark estimates rather than binding repair quotations.

### 2.7 Automotive AI Chatbot
- Contextual assistant analyzing natural language inquiries, OBD-II diagnostic trouble codes (e.g., P0300, P0420, P0171), overheating emergency instructions, fluid viscosity specifications, and repair estimates.
- Built-in heuristic rule-based expert engine operating independently without external API keys.

### 2.8 System Performance Telemetry
- Live monitoring at `/performance` providing endpoint hit counters, latency percentiles, error rates, database health pings, and automated test suite statistics.

---

## 3. Technology Architecture

- **Backend:** Python 3.10+ / 3.14.5, Flask 3.1.3, Werkzeug 3.1.9, Requests 2.34.2, Gunicorn 21.2.0
- **Database:** SQLite 3 with WAL mode, parameterized statements, foreign key cascades, and connection pooling
- **Frontend:** Vanilla HTML5, Vanilla CSS Design System (dark/light/warm themes), Three.js (WebGL 3D vehicle canvas), Leaflet.js 1.9.4
- **Testing:** Pytest 9.2.0 (56 automated test cases, 100% passing)

---

## 4. Local Installation & Setup

### Prerequisites
- Python 3.10 or newer (`python --version`)
- Git (`git --version`)

### Step 1: Navigate to Workspace
```powershell
cd C:\Project\Carbot_Main
```

### Step 2: Virtual Environment Setup
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies
```powershell
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

### Step 4: Environment Configuration
Copy `.env.example` to `.env`:
```powershell
Copy-Item .env.example .env
```

### Step 5: Initialize SQLite Database
```powershell
python -c "import database; database.init_db(); print('Database initialized successfully.')"
```

### Step 6: Execute Automated Test Suite
```powershell
python -m pytest -v
```

### Step 7: Launch CarBot
```powershell
python run_app.py
```
Access the application at `http://127.0.0.1:5000/`.

---

## 5. Security Architecture & Known Limitations

- **Authentication Rate Limiting:** In-memory sliding-window rate limiter (15 requests/min per IP) on `/api/auth/login` and `/api/auth/register`.  
  *Known Limitation:* Because rate limiting is in-memory per Python process, in a multi-worker production Gunicorn deployment each worker maintains its own dictionary. For distributed high-concurrency production deployments, an external shared cache backend (Redis/Memcached) or an upstream reverse proxy (Nginx `limit_req`) is required.
- **IDOR Protection:** Strict ownership verification across vehicles, service history, and quote requests.
- **SQL Injection Defense:** Positional parameterized statements (`?`) across all queries.
- **Session Security:** `HttpOnly=True`, `SameSite=Lax`, and `SESSION_COOKIE_SECURE` support.
- **Response Headers:** `X-Content-Type-Options: nosniff`, `X-Frame-Options: SAMEORIGIN`, `X-XSS-Protection: 1; mode=block`.
- **Secret Hygiene:** `.gitignore` excludes `.env`, `*.db`, logs, caches, and sensitive files.

---

## 6. Documentation Index

- [CARBOT_ARCHITECTURE.md](file:///c:/Project/Carbot_Main/CARBOT_ARCHITECTURE.md) – End-to-end architecture and pipeline maps
- [CARBOT_API_REFERENCE.md](file:///c:/Project/Carbot_Main/CARBOT_API_REFERENCE.md) – Full REST API reference
- [CARBOT_DATABASE_AUDIT.md](file:///c:/Project/Carbot_Main/CARBOT_DATABASE_AUDIT.md) – Database schema and audit notes
- [CARBOT_SECURITY_AUDIT.md](file:///c:/Project/Carbot_Main/CARBOT_SECURITY_AUDIT.md) – Security posture and IDOR mitigation
- [CARBOT_FEATURE_AUDIT.md](file:///c:/Project/Carbot_Main/CARBOT_FEATURE_AUDIT.md) – Category and specialty breakdown
- [CARBOT_TEST_REPORT.md](file:///c:/Project/Carbot_Main/CARBOT_TEST_REPORT.md) – Automated test suite results
- [CARBOT_DEPLOYMENT_GUIDE.md](file:///c:/Project/Carbot_Main/CARBOT_DEPLOYMENT_GUIDE.md) – Production runbooks and deployment
- [CARBOT_RELEASE_CHECKLIST.md](file:///c:/Project/Carbot_Main/CARBOT_RELEASE_CHECKLIST.md) – Pre-publication checklist
- [THIRD_PARTY_NOTICES.md](file:///c:/Project/Carbot_Main/THIRD_PARTY_NOTICES.md) – Original developer attribution & 3rd party notices
- [CONTRIBUTING.md](file:///c:/Project/Carbot_Main/CONTRIBUTING.md) – Contribution guidelines and standards
- [SECURITY.md](file:///c:/Project/Carbot_Main/SECURITY.md) – Security vulnerability reporting policy
- [CHANGELOG.md](file:///c:/Project/Carbot_Main/CHANGELOG.md) – Version history and release notes
- [LICENSE](file:///c:/Project/Carbot_Main/LICENSE) – Software license terms

---

## 7. License & Attribution

- **Project Foundation:** Original project developed by the original rights holder.
- **Current Maintainer:** Modified, audited, and maintained by **Arshid Ahmad Malik** (`malikarshid01430@gmail.com`).
- **Copyright:** &copy; 2025–2026 Original Project Contributors and Arshid Ahmad Malik. All Rights Reserved.
- **License Model:** CarBot Platform Software License. See [LICENSE](file:///c:/Project/Carbot_Main/LICENSE) for permitted personal, educational, and evaluation terms.
- **Third-Party Attributions:**
  - Map data: &copy; [OpenStreetMap contributors](https://www.openstreetmap.org/copyright) (ODbL)
  - Map rendering: Leaflet.js (BSD-2-Clause)
  - 3D visualizer: Three.js (MIT License)
  - Full third-party details are in [THIRD_PARTY_NOTICES.md](file:///c:/Project/Carbot_Main/THIRD_PARTY_NOTICES.md).
