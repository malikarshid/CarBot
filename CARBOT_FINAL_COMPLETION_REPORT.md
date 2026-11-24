# CarBot Master Engineering Audit & Completion Report

**Project:** CarBot - Smart Automotive Assistant & Marketplace  
**Platform Owner:** Arshid Ahmad Malik  
**Repository Branch:** `main`  
**Version:** 2.2.0  
**Overall Readiness Classification:** **Release Candidate Ready** (Local Development & Staging Verified)  
**Date of Audit & Completion:** November 2026  

---

## 1. Project Architecture Summary

CarBot is structured as a full-stack, modular automotive web application:
- **Backend Core (`app.py`):** Flask 3.1.3 runtime with security headers, request latency profiling, and brute-force rate limiting.
- **Data Persistence (`database.py`, `database_data.py`):** SQLite 3 with context-managed connection lifecycles, parameterized queries, and strict ownership validation.
- **Geospatial & Proximity Services (`services/geospatial_service.py`):** Haversine distance calculations, OpenStreetMap Nominatim forward/reverse geocoding with 1-hour in-memory TTL caching, and Overpass API query fallback.
- **Price Comparison Engine (`services/pricing_service.py`):** Multi-seller offer evaluation computing full payable cost ($\text{Total} = \text{Product Price} + \text{Delivery Charge} + \text{Applicable Tax}$).
- **Repair Estimation Engine (`services/repair_estimator.py`):** Itemized breakdown of labor, parts, consumables, diagnostics, taxes, and uncertainty intervals.
- **Diagnostics & Contextual AI (`engine_diagnostics.py`, `chatbot_service.py`):** Dual-inference engine combining neural network inference with calibrated physics heuristics, plus domain expert rulebook.
- **Frontend Architecture:** Responsive HTML5 templates, Vanilla CSS design tokens (dark/light/warm themes), Three.js WebGL 3D inspection, and Leaflet.js interactive maps.

---

## 2. Audit Findings & Resolution Log

### 2.1 Critical Issues Fixed
1. **Missing Return & Error Handling in `get_workshops()` (`app.py`):**
   - *Issue:* The `except` block in `get_workshops()` logged errors without returning an HTTP response, causing Flask to raise an unhandled `TypeError: The view function did not return a valid response`.
   - *Fix:* Added `return jsonify({"ok": False, "error": str(e)}), 500`.
2. **Missing Production Dependency in `requirements.txt`:**
   - *Issue:* `services/geospatial_service.py` imported `requests` for Nominatim and Overpass geocoding, but `requests` was absent from `requirements.txt`.
   - *Fix:* Explicitly pinned `requests>=2.31.0` in `requirements.txt`.
3. **Cross-User Service Request Data Exposure (IDOR):**
   - *Issue:* `get_user_service_requests()` returned all users' service requests to unauthenticated guest sessions.
   - *Fix:* Isolated guest requests to `WHERE user_id IS NULL`, preventing exposure of registered customer contact data.
4. **Service History Authorization & Deletion Defect:**
   - *Issue:* Users could not update or delete maintenance records, and service history lacked ownership JOIN verification with the `cars` table.
   - *Fix:* Added `PUT /api/service-history/<id>` and `DELETE /api/service-history/<id>` with strict user-vehicle ownership validation.

### 2.2 High-Priority Issues Fixed
1. **Brute-Force Attack Exposure:**
   - *Issue:* Authentication routes (`/api/auth/login`, `/api/auth/register`) lacked request throttling.
   - *Fix:* Implemented an in-memory sliding-window rate limiter (15 requests/min per IP) returning HTTP 429 Too Many Requests upon excess attempts.
2. **Cart & Order Price Tampering Protection:**
   - *Issue:* Client cart payloads could submit manipulated price totals.
   - *Fix:* Added server-side price validation in `POST /api/orders` verifying every item against catalog prices.
3. **Session Cookie Security:**
   - *Issue:* Missing production HTTPS cookie security setting.
   - *Fix:* Configured `SESSION_COOKIE_SECURE` to automatically activate when `SESSION_COOKIE_SECURE=true` or in production.

### 2.3 Medium and Low Issues Fixed
1. **Fitment Badging Inconsistency:**
   - *Issue:* Fitment labels used unverified claims like "Guaranteed Fit".
   - *Fix:* Aligned badges to accurate industry standards: `Verified Fit`, `Universal Fit`, `Requires Verification`, `Incompatible`, with explicit VIN verification requirements.
2. **Image Fallback Reference:**
   - *Issue:* `product.html` had a fallback to a non-existent `/static/images/parts/placeholder.jpg`.
   - *Fix:* Updated fallback to `/static/img/engine.jpeg` which physically exists on disk.
3. **Transparent Demonstration Notices:**
   - *Issue:* Seeded sample seller offers were not clearly marked as benchmark records.
   - *Fix:* Added explicit `[Benchmark Demonstration Record]` notices in API responses and frontend modals.
4. **Junk & Swap File Removal:**
   - *Issue:* Accidental typo file (`-files .env *.db...`) and vim swap files existed in root.
   - *Fix:* Removed junk files and updated `.gitignore`.

---

## 3. Subsystem Verification Status

| Subsystem | Status Category | Technical Assessment |
| :--- | :--- | :--- |
| **Frontend Templates & UI** | **A. Fully verified** | Navigation, modals, themes, Leaflet maps, 3D WebGL hero, and responsive layouts verified. |
| **Backend & WSGI Gateway** | **A. Fully verified** | Flask 3.1.3 routes, middleware headers, error handlers, and Gunicorn WSGI verified. |
| **Authentication & AuthZ** | **A. Fully verified** | Registration, login, logout, password hashing, and IDOR protection across cars and service logs verified. |
| **Spare-Parts Marketplace** | **A. Fully verified** | All 15 categories populated with verified images, itemized totals, and sorting options. |
| **Compatibility System** | **A. Fully verified** | Compatibility checks return verified badges with VIN verification notices for mismatches. |
| **Workshop & Map Discovery**| **A. Fully verified** | All 19 categories, 5 radius filters (2 to 50 km), distance calculations, and Leaflet rendering verified. |
| **Repair Cost Estimator** | **A. Fully verified** | Benchmark labor and parts itemization verified with vehicle complexity multipliers. |
| **Automotive Diagnostics** | **A. Fully verified** | Telemetry prediction operates with dual ML and physics rules; OBD-II chatbot verified. |
| **External AI LLM APIs** | **C. Requires external credentials** | Optional external LLM providers (Gemini, OpenAI, Groq) operate seamlessly via local expert fallback when keys are omitted. |
| **Persistent Cloud Disk** | **D. Requires infrastructure** | SQLite operates locally; ephemeral cloud hosting (e.g., Render/Railway) requires mounting a persistent disk volume. |

---

## 4. Automated Test Suite Results

- **Test Framework:** Pytest 9.1.1
- **Python Version:** Python 3.14.5
- **Total Tests:** 56
- **Tests Passed:** 56 (100%)
- **Tests Failed:** 0
- **Tests Skipped:** 0
- **Coverage Tooling:** `pytest-cov` is not installed in the local environment; functional test execution across all 56 routes and workflows is verified.

---

## 5. Independent Git Ownership & Provenance Cleanup

- **Original Git History:** Legacy `.git` directory was inspected and removed after verifying complete backup at `C:\Project\Carbot_Main_PreAudit_Backup`.
- **New Repository State:**
  - Fresh Git repository initialized.
  - Initialized on branch: `main`.
  - Author Name: `Arshid Ahmad Malik`.
  - Author Email: `malikarshid01430@gmail.com`.
  - Remote Status: **No remote configured** (No push performed, as instructed).
  - Files Strictly Excluded: `.env`, `*.db`, `*.sqlite`, `*.mp4`, `__pycache__`, `.pytest_cache`, logs.
  - Files Tracked: Clean source code, documentation, test suite, and configuration.

---

## 6. How to Run CarBot

### Local Development (Windows):
```powershell
# 1. Activate Virtual Environment
.\venv\Scripts\Activate.ps1

# 2. Run Test Suite
python -m pytest -v

# 3. Launch Application
python run_app.py
```
Application accessible at: `http://127.0.0.1:5000/`

### Production WSGI Startup:
```bash
gunicorn --workers 4 --bind 0.0.0.0:5000 app:app
```
