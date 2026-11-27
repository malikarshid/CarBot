# CarBot 2.4.0 — System Architecture & Topology

**Document Version:** 2.4.0  
**Status:** Stable Release  
**Platform Owner:** Arshid Ahmad Malik  
**Maintainer:** Electronics and Communication (ECE) Engineer  

---

## 1. Architectural Philosophy

CarBot is built on four core architectural principles:
1. **Decoupled Failure Domains:** Transient external failures (e.g. SMTP connectivity, geocoding timeouts) must never interrupt database transactions or cause data loss.
2. **Defensive Parameterization:** All client-provided data is validated through sliding-window rate limiters, schema sanitizers, and parameterized SQLite queries before execution.
3. **Calibrated Physics Fallback:** Engine diagnostics prioritize mathematical models (calibrated thermodynamic curves) so diagnostics function reliably without requiring external GPU/TensorFlow dependencies.
4. **Zero-Leak Transparency:** Internal error traces, SMTP secrets, and customer PII are strictly sanitized before reaching logs or client responses.

---

## 2. High-Level System Topology

```mermaid
graph TD
    subgraph Client Tier
        Browser["Modern Browser (Desktop / Mobile)"]
        ThreeCanvas["Three.js 3D Wireframe Canvas"]
        LeafletMap["Leaflet.js Workshop Map"]
        Browser --> ThreeCanvas
        Browser --> LeafletMap
    end

    subgraph Edge & Security Tier
        WSGI["WSGI Gateway (Gunicorn / Waitress / Flask Dev)"]
        RateLimiter["Sliding-Window Rate Limiter (IP-based)"]
        HoneypotFilter["Honeypot Anti-Spam Filter"]
        Browser -->|HTTPS / REST JSON| WSGI
        WSGI --> RateLimiter
        RateLimiter --> HoneypotFilter
    end

    subgraph Core Application Tier
        AppController["Flask REST Controller (app.py)"]
        HoneypotFilter --> AppController
    end

    subgraph Service Tier
        DiagEngine["Engine Diagnostics (engine_diagnostics.py)"]
        ChatEngine["Chatbot NLP Resolver (chatbot_service.py)"]
        PricingEngine["Pricing & Offers (services/pricing_service.py)"]
        RepairEngine["Repair Estimator (services/repair_estimator.py)"]
        GeoEngine["Geospatial Locator (services/geospatial_service.py)"]
        EmailEngine["Transactional SMTP (services/email_service.py)"]
        
        AppController --> DiagEngine
        AppController --> ChatEngine
        AppController --> PricingEngine
        AppController --> RepairEngine
        AppController --> GeoEngine
        AppController --> EmailEngine
    end

    subgraph Data & Storage Tier
        DB["SQLite 3 Database (carbot.db) - WAL Mode"]
        AppController -->|Parameterized CRUD| DB
        EmailEngine -->|Pre-dispatch Commit / Post-acceptance Update| DB
    end

    subgraph External Infrastructure
        Nominatim["OpenStreetMap Nominatim Geocoding"]
        Gmail["Google SMTP Service (smtp.gmail.com:587)"]
        GeoEngine -.->|HTTP Lat/Lng Lookup| Nominatim
        EmailEngine -->|STARTTLS Authenticated 250 OK| Gmail
    end
```

---

## 3. Subsystem Breakdown

### 3.1 Web & REST Routing (`app.py`)
* Acts as the single entry point for all client requests.
* Enforces HTTP methods, parses JSON payloads, and handles session cookies (`HttpOnly`, `SameSite=Lax`).
* Dispatches requests to specialized service modules without embedding heavy domain logic directly in routes.

### 3.2 Data Tier (`database.py` & `carbot.db`)
* Utilizes SQLite3 with `PRAGMA journal_mode=WAL;` to allow simultaneous readers and a single concurrent writer without database locking.
* Foreign key enforcement (`PRAGMA foreign_keys=ON;`) ensures referential integrity across users, vehicles, and service history.
* Employs Python context managers (`with get_db() as conn:`) guaranteeing automated commit and rollback handling.

### 3.3 Transactional Email Service (`services/email_service.py`)
* Implements RFC-3207 compliant STARTTLS handshakes over port 587.
* Features a strict 8-stage state machine (`connecting`, `ehlo_initial`, `starttls`, `ehlo_post_tls`, `authentication`, `transmitting`, `quit`, `completed`).
* Redacts credentials from all logs and error objects via `_sanitize_error_message()`.

### 3.4 Predictive Engine Diagnostics (`engine_diagnostics.py`)
* Ingests sensor metrics: RPM (0–10,000), Coolant Temperature (0–150°C), and Engine Oil Level (0–100%).
* Calculates composite health scores using non-linear penalty curves and thermodynamic overheating risk formulas.
* Gracefully imports TensorFlow models if present, while defaulting seamlessly to deterministic physics evaluation.

### 3.5 Spare Parts & Workshop Marketplace (`catalog_data.py`, `services/`)
* **Pricing Engine:** Compares offers across sellers, factoring in item condition (OEM New, Remanufactured, Used), base price, shipping fees, and seller reputation ratings.
* **Geospatial Service:** Computes spherical surface distances using the Haversine trigonometric formula to return the closest certified workshops to the driver's coordinates.

---

## 4. Primary Sequence Flows

### 4.1 Inbound Contact Owner Notification Flow

```mermaid
sequenceDiagram
    autonumber
    actor Visitor
    participant Frontend as carbot-core.js
    participant Controller as app.py (/api/contact)
    participant Storage as database.py
    participant Dispatcher as email_service.py
    participant SMTP as smtp.gmail.com

    Visitor->>Frontend: Enters contact inquiry & clicks submit
    Frontend->>Frontend: Checks client validation & honeypot
    Frontend->>Controller: POST /api/contact {JSON payload}
    Controller->>Controller: Verifies rate limit (max 5 / 10 min)
    Controller->>Storage: INSERT inquiry (email_sent = 0)
    Controller->>Dispatcher: send_owner_contact_notification(payload)
    
    activate Dispatcher
    Dispatcher->>SMTP: Connect, EHLO, STARTTLS, EHLO
    Dispatcher->>SMTP: AUTH PLAIN (Google App Password)
    alt Auth Accepted (235) & Transmission Succeeded (250)
        SMTP-->>Dispatcher: 250 2.0.0 OK (Accepted for delivery)
        Dispatcher-->>Controller: {status: 'delivered', delivered: true}
        Controller->>Storage: UPDATE inquiry SET email_sent = 1
        Controller-->>Frontend: 201 Created {email_delivered: true}
        Frontend->>Visitor: Shows green success confirmation
    else Auth Failed (535) or Network Interrupted
        SMTP-->>Dispatcher: Disconnect / Auth Error
        Dispatcher-->>Controller: {status: 'failed', delivered: false}
        Controller-->>Frontend: 201 Created {email_delivered: false}
        Frontend->>Visitor: Shows amber alert (inquiry saved, email pending)
    end
    deactivate Dispatcher
```

---

## 5. Security & Isolation Architecture

* **Network Boundary:** The development server binds locally to `127.0.0.1:5000`. In production, a reverse proxy (Nginx or Cloudflare) terminates TLS and forwards headers (`X-Forwarded-For`).
* **Environment Separation:** Sensitive credentials reside exclusively in `backend/.env`, which is strictly excluded from Git. Public templates (`backend/.env.example`) provide placeholder schemas.
* **User Isolation:** All vehicle and service-history update/delete operations verify that the authenticated user owns the target record, preventing Insecure Direct Object References (IDOR).
