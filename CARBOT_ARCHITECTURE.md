# CarBot Architectural Specification

**Platform Owner:** Arshid Ahmad Malik  
**Version:** 2.2.0  
**Stack:** Python 3.10+, Flask, SQLite 3, HTML5, CSS3, JavaScript, Leaflet.js, Three.js  

---

## 1. System Overview

CarBot is an automotive assistance and marketplace platform designed to bridge vehicle diagnostics, parts identification, transparent price estimation, and local repair provider discovery.

```
                      +-----------------------------+
                      |      Client Browsers        |
                      |  (Desktop, Tablet, Mobile)  |
                      +--------------+--------------+
                                     |
                                     v
                       +-------------+-------------+
                       |    Flask Application      |
                       |         (app.py)          |
                       +------+------+------+------+
                              |      |      |
            +-----------------+      |      +------------------+
            |                        |                         |
            v                        v                         v
+-----------+-----------+  +---------+---------+     +---------+---------+
|     database.py       |  |  services/        |     |  engine_diagnostics
|  - Users & Sessions   |  |  - geospatial     |     |  - ML Inference   |
|  - Garage Vehicles    |  |  - pricing        |     |  - Physics Rules  |
|  - Parts & Offers     |  |  - repair estimate|     +-------------------+
|  - Service Providers  |  +-------------------+
|  - Service History    |
+-----------+-----------+
            |
            v
+-----------+-----------+
|    SQLite Engine      |
|     (carbot.db)       |
+-----------------------+
```

---

## 2. Core Subsystems

### 2.1 Backend Core (`app.py`)
- **Web Server Gateway:** Flask application with modular routing.
- **Middleware:** Security response headers (`X-Content-Type-Options: nosniff`, `X-Frame-Options: SAMEORIGIN`, `X-XSS-Protection: 1; mode=block`, `Referrer-Policy: strict-origin-when-cross-origin`, `X-Platform: CarBot 2.2.0 by Arshid Ahmad Malik`).
- **Telemetry Middleware:** Request duration measurement, HTTP status tracking, and error auditing.
- **Rate Limiting:** In-memory sliding window rate limiter safeguarding authentication endpoints (`/api/auth/login`, `/api/auth/register`) against brute-force attacks.

### 2.2 Relational Database Layer (`database.py`)
- **Connection Management:** Context-managed SQLite connections with explicit WAL mode support, foreign key enforcement (`PRAGMA foreign_keys = ON`), and row factory dictionaries.
- **Schema Separation:**
  1. `users`: Credentials stored via Werkzeug PBKDF2:SHA256 password hashes.
  2. `cars`: User vehicles with clamped physical telemetry ranges.
  3. `parts`: 15 automotive categories with JSON specs and fitment criteria.
  4. `part_offers`: Multi-seller itemized pricing records.
  5. `service_providers`: Verified local workshop and roadside directory across 19 categories.
  6. `service_requests`: Dispatch inquiries linked to providers.
  7. `service_history`: Authorized digital maintenance logbook entries.
  8. `orders`: Parts marketplace checkout logs.

### 2.3 Geospatial Service (`services/geospatial_service.py`)
- **Distance Formula:** Haversine great-circle calculation yielding precision kilometer distances.
- **Geocoding:** Integration with OpenStreetMap Nominatim with memory-based TTL caching to respect usage policies.
- **Nearby Discovery:** OpenStreetMap Overpass API queries filtered by automotive amenity tags with fallback to verified benchmark directory records.

### 2.4 Pricing & Comparison Engine (`services/pricing_service.py`)
- Computes total cost: $\text{Total} = \text{Product Price} + \text{Delivery Charge} + \text{Applicable Tax}$.
- Groups offers like-for-like by condition (`New OEM`, `New Genuine`, `Aftermarket`, `Refurbished`).
- Evaluates value scores: $\frac{\text{Rating}}{\text{Total Cost}} \times 100$.

### 2.5 Repair Cost Estimator (`services/repair_estimator.py`)
- Standard labor benchmarks across major mechanical procedures.
- Vehicle complexity scaling (European luxury, EV, and high-volume standard vehicles).
- Itemized breakdown of parts, certified labor, shop consumables, diagnostic fees, and uncertainty intervals ($\pm 15\%$).

### 2.6 Automotive Diagnostics & AI (`engine_diagnostics.py`, `chatbot_service.py`)
- Neural network input vector: normalized mileage, RPM ratio, coolant temperature, and oil level.
- High-precision physics heuristic fallback operating seamlessly when TensorFlow is not installed.
- Domain expert rulebook handling OBD-II trouble codes, overheating emergencies, maintenance schedules, and parts lookup.

---

## 3. Data Integrity & Ownership Rules
- Vehicles and service history records require strict ownership authorization matching the active session ID.
- Unauthenticated guests can view public demo records but cannot modify or delete registered user vehicles or service history.
