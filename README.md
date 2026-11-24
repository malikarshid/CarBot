# CarBot - Smart Automotive Assistant & Marketplace

**Platform Owner:** Arshid Ahmad Malik  
**Version:** 2.2.0  
**Technology Stack:** Python 3.10+, Flask, SQLite 3, HTML5, CSS3, JavaScript, Leaflet.js, Three.js  
**Operational Status:** Release Candidate Ready (Local Development & Staging Verified)  

---

## 1. Executive Summary

CarBot is a comprehensive automotive platform uniting vehicle health diagnostics, digital fleet management, a 15-category spare parts catalog with exact fitment checking, multi-seller price comparison, interactive workshop and emergency service mapping across 19 specialties, transparent repair cost estimation, and quote request workflows.

---

## 2. Key Modules & Functional Overview

### 2.1 Predictive Engine Health Telemetry
- Evaluates real-time engine vitals: Engine RPM, Coolant Temperature, Oil Level, and Vehicle Mileage.
- Operates a dual-inference pipeline: TensorFlow neural network when models and dependencies are loaded, transitioning seamlessly to calibrated mechanical physics heuristics when running in lightweight environments.
- Outputs diagnostic status (`Good`, `Warning`, `Danger`), factor breakdown, compound risk warnings, and actionable recommendations.

### 2.2 Digital Vehicle Garage & Service History
- Persistent multi-car fleet management backed by SQLite.
- Tracks vehicle specifications (Make, Model, Year, Engine, Color, Plate, Notes).
- Enforces strict user isolation: registered user vehicles cannot be viewed, altered, or deleted by unauthorized sessions or guest users.
- Digital service book allows logging, reviewing, updating, and deleting maintenance entries.

### 2.3 Automotive Spare-Parts Marketplace & Price Comparison
- 15 automotive categories: Engine, Braking, Suspension & Steering, Electrical, Cooling, Transmission, Fuel & Air, HVAC, Body, Interior, Tyres & Wheels, Exhaust & Emissions, Lubricants & Maintenance, Accessories, and EV Components.
- Multi-seller offer evaluation computing true total payable cost: Total = Product Price + Delivery Fee + Applicable Tax.
- Sorting by lowest total cost, best value score, OEM genuine status, and fastest delivery.
- Demonstration records are transparently identified as benchmark catalog entries.

### 2.4 Vehicle Compatibility & Fitment Workflow
- Compatibility engine verifying make, model, model year, and engine specifications.
- Fitment badges:
  - `Verified Fit`: Explicit vehicle model and year match.
  - `Universal Fit`: Standardized component across vehicles.
  - `Requires Verification`: Potential fitment mismatch; requires 17-character VIN verification.
  - `Incompatible`: Explicitly non-fitting component.

### 2.5 Location & Workshop Discovery (19 Specialties)
- Browser geolocation with manual city, locality, or PIN code fallback.
- OpenStreetMap Nominatim forward and reverse geocoding with 1-hour in-memory TTL caching.
- Proximity calculations via the Haversine formula with radius filtering (2 km, 5 km, 10 km, 25 km, 50 km).
- 19 automotive specialties: independent mechanics, brand dealerships, towing recovery, battery specialists, EV centers, tire vans, and inspection hubs.
- Interactive Leaflet.js map with custom categorized markers and one-click Google Maps turn-by-turn navigation.

### 2.6 Transparent Repair Cost Estimator
- Itemized benchmark cost calculations covering parts, certified labor hours, consumables, diagnostic fees, regional taxes, and +/-15% uncertainty intervals.
- Luxury and powertrain complexity scaling for European luxury marques and high-voltage EVs.

### 2.7 Automotive AI Chatbot
- Contextual expert engine analyzing natural language inquiries, OBD-II diagnostic trouble codes (e.g., P0300, P0420, P0171), overheating emergency instructions, fluid viscosity specifications, and repair estimates.
- Built-in domain expert fallback operating independently without external API keys.

### 2.8 System Performance Telemetry
- Live monitoring at `/performance` providing endpoint hit counters, latency percentiles, error rates, database health pings, and automated test suite statistics.

---

## 3. Technology Architecture

- **Backend:** Python 3.10+ / 3.14.5, Flask 3.1.3, Werkzeug 3.1.8, Requests 2.34.2, Gunicorn 21.2.0
- **Database:** SQLite 3 with WAL mode, parameterized statements, foreign key cascades, and connection pooling
- **Frontend:** Vanilla HTML5, Vanilla CSS Design System (dark/light/warm themes), Three.js (WebGL 3D vehicle canvas), Leaflet.js 1.9.4
- **Testing:** Pytest 9.1.1 (56 automated test cases, 100% passing)

---

## 4. Windows 11 Local Installation & Setup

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

## 5. REST API Overview

| Route | Method | Description |
| :--- | :--- | :--- |
| `/api/health` | GET | System health, version, database connectivity |
| `/api/performance` | GET | Performance telemetry and request metrics |
| `/api/auth/register` | POST | User registration with password hashing |
| `/api/auth/login` | POST | User authentication with rate limiting |
| `/api/auth/logout` | POST | Terminate active session |
| `/api/auth/me` | GET | Current session profile |
| `/api/cars` | GET / POST | List user vehicles / Add new vehicle |
| `/api/cars/<id>` | GET / PUT / DELETE | Vehicle detail, update, delete |
| `/api/predict-engine-health` | POST | Engine diagnostic telemetry evaluation |
| `/api/chatbot` | POST | Automotive expert chat processing |
| `/api/parts` | GET | 15-category spare parts catalog |
| `/api/parts/<id>/offers` | GET | Multi-seller price comparison |
| `/api/vehicle-compatibility/check` | GET | Fitment verification badge query |
| `/api/providers` | GET | Nearby workshop discovery across 19 categories |
| `/api/geocode` | GET | Forward geocoding via OpenStreetMap |
| `/api/reverse-geocode` | GET | Reverse coordinate geocoding |
| `/api/repair-jobs` | GET | Repair procedure benchmark catalog |
| `/api/repair-estimate` | POST | Itemized repair cost estimation |
| `/api/service-requests` | GET / POST | User quote requests listing / submission |
| `/api/service-history/<car_id>` | GET | Authorized vehicle maintenance logs |
| `/api/service-history/<rec_id>` | PUT / DELETE | Update / delete maintenance log |

---

## 6. Security Posture

- **Rate Limiting:** Sliding-window rate limiter (15 requests/min per IP) on `/api/auth/login` and `/api/auth/register` returning HTTP 429 upon excess attempts.
- **IDOR Protection:** Strict ownership verification across vehicles, service history, and quote requests.
- **SQL Injection Defense:** Positional parameterized statements (`?`) across all queries.
- **Session Security:** `HttpOnly=True`, `SameSite=Lax`, and `SESSION_COOKIE_SECURE` support.
- **Response Headers:** `X-Content-Type-Options: nosniff`, `X-Frame-Options: SAMEORIGIN`, `X-XSS-Protection: 1; mode=block`.
- **Secret Hygiene:** `.gitignore` excludes `.env`, `*.db`, logs, caches, and sensitive files.

---

## 7. Production Deployment

CarBot is production-ready for WSGI application servers:
```bash
gunicorn --workers 4 --bind 0.0.0.0:5000 app:app
```
For cloud platforms (Render, Railway, VPS), attach persistent disk storage for `carbot.db` and set `FLASK_ENV=production`, `SECRET_KEY=<random_hex>`, and `SESSION_COOKIE_SECURE=true`. Consult `CARBOT_DEPLOYMENT_GUIDE.md` for complete guides.

---

## 8. License & Ownership

- **Platform Owner:** Arshid Ahmad Malik
- **Copyright:** (c) 2026 Arshid Ahmad Malik. All Rights Reserved.
- **Third-Party Attributions:** OpenStreetMap (c) OpenStreetMap contributors (ODbL), Leaflet.js (BSD-2-Clause), Three.js (MIT).
