# CarBot — Smart Automotive Intelligence Platform

<p align="center">
  <img src="static/img/engine.jpeg" alt="CarBot Engine Architecture" width="220" style="border-radius: 12px; box-shadow: 0 8px 24px rgba(0, 229, 255, 0.25);" />
</p>

<p align="center">
  <strong>Next-Generation Vehicle Telemetry, Predictive Health Diagnostics, Spare Parts Procurement & Verified Owner Communication</strong>
</p>

<p align="center">
  <a href="#release-notes"><img src="https://img.shields.io/badge/Release-2.4.0%20Stable-00e5ff.svg?style=for-the-badge&logo=git&logoColor=080c14" alt="Release 2.4.0 Stable"></a>
  <a href="#technology-stack"><img src="https://img.shields.io/badge/Python-3.10%20%7C%203.11%20%7C%203.12%20%7C%203.13%20%7C%203.14-blue.svg?style=for-the-badge&logo=python&logoColor=white" alt="Python Versions"></a>
  <a href="#technology-stack"><img src="https://img.shields.io/badge/Flask-3.x-black.svg?style=for-the-badge&logo=flask&logoColor=white" alt="Flask Framework"></a>
  <a href="#database-documentation"><img src="https://img.shields.io/badge/Database-SQLite3-003B57.svg?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite3"></a>
  <a href="#testing-and-quality-assurance"><img src="https://img.shields.io/badge/Tests-80%20Passing-10b981.svg?style=for-the-badge&logo=pytest&logoColor=white" alt="80 Passing Tests"></a>
  <a href="#security-best-practices"><img src="https://img.shields.io/badge/Security-Strict%20Zero--Leak-f59e0b.svg?style=for-the-badge&logo=shield&logoColor=white" alt="Security Verified"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-CarBot%20License-purple.svg?style=for-the-badge" alt="License"></a>
</p>

---

## Table of Contents

1. [Project Overview](#1-project-overview)
2. [Key Capabilities & Implemented Features](#2-key-capabilities--implemented-features)
3. [Technology Stack](#3-technology-stack)
4. [System Architecture Overview](#4-system-architecture-overview)
5. [Project Directory Structure](#5-project-directory-structure)
6. [Installation & Setup](#6-installation--setup)
7. [Environment Configuration](#7-environment-configuration)
8. [Application Flowcharts](#8-application-flowcharts)
   - [8.1 Overall Application Workflow](#81-overall-application-workflow)
   - [8.2 Contact Owner Workflow](#82-contact-owner-workflow)
   - [8.3 Authenticated SMTP Delivery Engine](#83-authenticated-smtp-delivery-engine)
   - [8.4 Decoupled Persistence & Status Update](#84-decoupled-persistence--status-update)
   - [8.5 Security & Defense Flow](#85-security--defense-flow)
9. [API Endpoint Documentation](#9-api-endpoint-documentation)
10. [Database Schema & Architecture](#10-database-schema--architecture)
11. [Verified Contact Owner Email System](#11-verified-contact-owner-email-system)
12. [Testing & Quality Assurance](#12-testing--quality-assurance)
13. [Security Architecture & Protection Controls](#13-security-architecture--protection-controls)
14. [Troubleshooting Guide](#14-troubleshooting-guide)
15. [Release Notes (v2.4.0)](#15-release-notes-v240)
16. [Future Roadmap (Planned Features)](#16-future-roadmap-planned-features)
17. [License & Attribution](#17-license--attribution)
18. [Platform Maintainer & Credits](#18-platform-maintainer--credits)

---

## 1. Project Overview

### What is CarBot?
**CarBot** is a modular, high-performance, responsive automotive SaaS and vehicle intelligence platform designed to bridge the gap between driver telemetry, predictive mechanical diagnostics, local garage service scheduling, and spare parts procurement.

### The Problem It Solves
Modern vehicle ownership is fragmented across disconnected systems: diagnostic trouble codes (OBD-II) are cryptic to vehicle owners, garage labor costs vary wildly without transparent estimating models, spare parts pricing lacks competitive transparency across local sellers, and automotive software is frequently locked behind cumbersome subscription apps or outdated portals.

### Who Is It Built For?
* **Vehicle Owners & Fleet Managers:** Instantaneous access to sensor telemetry (RPM, engine coolant temperature, oil level), maintenance record tracking, and transparent quote estimation.
* **Independent Garages & Technicians:** Verified discovery platform with categorical service requests and direct inquiry routing.
* **Automotive Technology Evaluators:** A clean, zero-leak Python Flask reference architecture adhering strictly to parameterization, decoupled persistence, defensive rate limiting, and zero-compromise SMTP delivery semantics.

---

## 2. Key Capabilities & Implemented Features

### Verified Implemented Features

| Domain | Implemented Capabilities |
|---|---|
| **Predictive Engine Diagnostics** | Mathematical physics-based inference engine evaluating operating temperatures, RPM thresholds, and oil degradation curves with overheat hazard classification. |
| **Automotive Assistant (Chatbot)** | Contextual natural-language trouble code resolver (OBD-II standard codes: P0300, P0171, P0420, etc.) with emergency safety instructions and ownership attribution. |
| **Fleet & Vehicle Management** | Full CRUD lifecycle for vehicles (Make, Model, Year, Mileage, Engine specs, License plate) with multi-user isolation and guest session boundaries. |
| **Service History Ledger** | Comprehensive service records tracking maintenance type, workshop, date, odometer reading, and itemized costs with IDOR protection between registered users. |
| **Spare Parts Multi-Seller Marketplace** | 15 distinct categories (Braking, Suspension, Electrical, Powertrain, etc.) with real-time multi-vendor price sorting (`cheapest_total`, `fastest_delivery`, `highest_rated`). |
| **Certified Workshop Discovery** | Geocoded garage locating engine calculating Haversine distance, city filtering, verified badges, and direct quotation service requests. |
| **Repair Cost Estimator** | Algorithmic estimation multiplying standard labor hours, hourly rates, and luxury brand multipliers across localized repair regions. |
| **Verified Contact Form & Dispatch** | Validated, honeypot-protected owner contact gateway with decoupled SQLite persistence and authenticated Gmail SMTP direct delivery. |
| **Security & Spam Defenses** | Sliding-window IP rate limiters (5 per 10 min for contact, 15 per min for auth), CSRF tokenization, SQL injection prevention via parameterized bindings, and automated secret redacting. |

### Planned vs. Implemented Matrix
* **Implemented:** Full Flask REST API, SQLite WAL persistence, physics-based diagnostics, multi-seller catalog, repair estimator, verified Gmail SMTP notification, luxury automotive UI.
* **Planned (Future):** Hardware CAN-bus Bluetooth streaming adapter, Stripe/Razorpay payment gateway integration, mobile push notifications via WebPush API.

---

## 3. Technology Stack

```
+--------------------------------------------------------------------------+
|                            CARBOT TECHNOLOGY STACK                        |
+--------------------------------------------------------------------------+
| Application Runtime : Python 3.10 - 3.14 (Validated on Windows & Linux)   |
| Web Framework       : Flask 3.0.x (RESTful architecture, Jinja templates)|
| Database Engine     : SQLite 3 (WAL mode enabled, strict foreign keys)    |
| Frontend Core       : HTML5, CSS3 Custom Properties, Vanilla JavaScript  |
| 3D Visualization    : Three.js Interactive Engine Wireframe Rendering     |
| Mapping & Geocoding : Leaflet.js, OpenStreetMap Nominatim Engine          |
| Email Infrastructure: Python smtplib, TLS 1.3, Gmail SMTP (Port 587)      |
| Production Server   : Gunicorn WSGI / Waitress (Windows compatible)       |
| Test Automation     : Pytest 8.x, Compileall Bytecode Auditor            |
+--------------------------------------------------------------------------+
```

---

## 4. System Architecture Overview

CarBot operates a layered, decoupled architecture designed to prevent single-point failures. Network transport, database persistence, and external notifications operate with strict isolation boundaries.

```mermaid
graph TD
    Client["Visitor / Vehicle Owner Browser"] -->|HTTPS / HTTP| WSGI["Web Server / WSGI Gateway"]
    WSGI --> FlaskApp["CarBot Core Engine (app.py)"]
    
    subgraph Security Layer
        FlaskApp --> RateLimiter["Sliding-Window Rate Limiter"]
        RateLimiter --> InputSanitizer["Schema Validator & Honeypot Trap"]
    end
    
    subgraph Business Logic Services
        InputSanitizer --> DiagSvc["Engine Diagnostics (engine_diagnostics.py)"]
        InputSanitizer --> ChatSvc["Automotive Chatbot (chatbot_service.py)"]
        InputSanitizer --> PricingSvc["Multi-Seller Pricing (pricing_service.py)"]
        InputSanitizer --> RepairSvc["Repair Estimator (repair_estimator.py)"]
        InputSanitizer --> GeoSvc["Geospatial Locator (geospatial_service.py)"]
        InputSanitizer --> EmailSvc["Email Dispatcher (services/email_service.py)"]
    end
    
    subgraph Data Tier
        InputSanitizer --> DB["SQLite Database (carbot.db)"]
        EmailSvc -->|Save First: email_sent=0| DB
        EmailSvc -->|Update: email_sent=1 on 250 OK| DB
    end
    
    subgraph External Notification Infrastructure
        EmailSvc -->|STARTTLS / Port 587| GmailSMTP["Google SMTP Server (smtp.gmail.com)"]
        GmailSMTP -->|Inbound Notification| OwnerMailbox["Owner Inbox (malikarshid01430@gmail.com)"]
    end
```

---

## 5. Project Directory Structure

```text
C:\Project\Carbot_Main\
├── .env.example                       # Root environment template (placeholders only)
├── .env.development.example           # Development configuration preset
├── .env.production.example            # Production configuration preset
├── .gitignore                         # Comprehensive secret & cache exclusion manifest
├── .hintrc                            # Web accessibility and linting rules
├── LICENSE                            # Platform license and copyright notices
├── README.md                          # Primary project documentation
├── requirements.txt                   # Production and test dependency specifications
│
├── app.py                             # Central Flask REST controller & route definitions
├── database.py                        # SQLite schema definitions, connections & ORM helpers
├── engine_diagnostics.py              # Physics & threshold engine condition scoring
├── chatbot_service.py                 # Natural language trouble code resolution engine
├── catalog_data.py                    # Static spare parts definitions & workshops catalog
│
├── backend/                           # Secure backend environment configuration
│   ├── .env                           # PRIVATE: Active credentials (Strictly Git-ignored)
│   └── .env.example                   # Public reference template with safe dummy values
│
├── services/                          # Decoupled business logic micro-services
│   ├── email_service.py               # RFC-3207 TLS email notification & stage diagnostic engine
│   ├── geospatial_service.py          # Proximity search, Haversine math & Nominatim geocoding
│   ├── pricing_service.py             # Multi-seller comparison, sorting & fee calculations
│   └── repair_estimator.py            # Labor matrix, regional index & luxury brand multipliers
│
├── static/                            # Static asset distribution
│   ├── css/
│   │   └── carbot-theme.css           # Luxury dark automotive design system & responsive UI
│   ├── js/
│   │   ├── carbot-3d.js               # Three.js 3D chassis & engine wireframe canvas
│   │   └── carbot-core.js             # Client state manager, cart, validation & API bindings
│   └── img/
│       ├── engine.jpeg                # High-resolution telemetry visual asset
│       └── parts/                     # Spare parts catalog graphic assets
│
├── templates (Root HTML Views)/       # Jinja2 view pages served by Flask
│   ├── index.html                     # Primary landing page, owner profile & contact portal
│   ├── dashboard.html                 # Vehicle telemetry, speedometers & gauge dashboard
│   ├── my-cars.html                   # Fleet inventory management & service history
│   ├── models.html                    # 3D interactive vehicle component viewer
│   ├── product.html                   # Spare parts catalog with live multi-seller comparison
│   ├── workshop.html                  # Interactive garage locator & service quote submission
│   ├── performance.html               # Live diagnostics benchmark, latency & server monitor
│   ├── login.html                     # Secure user authentication interface
│   └── signup.html                    # New account registration interface
│
├── tests/                             # Comprehensive automated test suite (80 Passing Tests)
│   ├── test_carbot.py                 # 56 Core functional, CRUD, telemetry & auth tests
│   ├── test_contact_and_email.py      # 11 Contact form, honeypot & SMTP delivery tests
│   ├── test_contact_security_audit.py # 7 Security injection, payload & edge-case tests
│   └── test_environment_and_security.py # 6 Environment loader, secret enforcement & alias tests
│
└── docs/                              # Dedicated engineering documentation
    ├── ARCHITECTURE.md                # System topology, sequence flows & design principles
    ├── API_DOCUMENTATION.md           # Exhaustive REST API contract specifications
    ├── DATABASE_SCHEMA.md             # Complete SQLite ER models & table column dictionaries
    ├── EMAIL_DELIVERY.md              # Deep dive on TLS protocol, App Passwords & diagnostics
    ├── SECURITY.md                    # Cybersecurity controls, sanitization & secret management
    ├── INSTALLATION_GUIDE.md          # Step-by-step Windows & Linux deployment manuals
    ├── TESTING_GUIDE.md               # QA test execution, coverage benchmarks & mocking
    ├── TROUBLESHOOTING.md             # Diagnostic remedies for common setup and runtime errors
    └── RELEASE_NOTES_2.4.0.md         # Official 2.4.0 release highlights and change log
```

---

## 6. Installation & Setup

### Prerequisites
* Windows 10/11, macOS, or Linux (Ubuntu 22.04+ recommended)
* Python 3.10 or higher (Python 3.12+ recommended)
* Git installed and configured on your system

### Windows PowerShell Quickstart

```powershell
# 1. Clone the repository
git clone https://github.com/your-username/carbot-main.git
cd carbot-main

# 2. Initialize a clean virtual environment
python -m venv venv

# 3. Activate the virtual environment
.\venv\Scripts\Activate.ps1

# 4. Upgrade pip and install validated dependencies
python -m pip install --upgrade pip
pip install -r requirements.txt

# 5. Initialize the environment configuration
Copy-Item backend\.env.example backend\.env

# 6. Verify database schema initialization
python -c "import database; database.init_db(); print('Database verified successfully.')"

# 7. Start the local Flask development server
python app.py
```

The application will be accessible at: **`http://127.0.0.1:5000`**.

---

## 7. Environment Configuration

CarBot utilizes a hierarchical environment architecture. System OS variables take strict priority (`override=False`), followed by `backend/.env`, with root `.env` acting as a backward-compatible secondary fallback.

### Sample Configuration (`backend/.env.example`)

```dotenv
# ==============================================================================
# CARBOT 2.4.0 — ENVIRONMENT CONFIGURATION TEMPLATE
# ==============================================================================

# Flask Core Configuration
FLASK_ENV=development
FLASK_DEBUG=1
SECRET_KEY=replace_with_a_cryptographically_secure_random_key_min_32_chars

# Platform Owner Information
OWNER_NAME=Arshid Ahmad Malik
OWNER_PROFESSION=Electronics and Communication (ECE) Engineer
OWNER_POSITION=Platform Owner & Lead Developer
OWNER_EMAIL=malikarshid01430@gmail.com
OWNER_MOBILE=+91-9682397579

# Gmail SMTP Delivery Configuration
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USE_TLS=true
SMTP_USERNAME=malikarshid01430@gmail.com
# Google App Password generated from https://myaccount.google.com/security
# (Format: 16 lowercase characters; spaces are automatically normalized by CarBot)
SMTP_PASSWORD=your_16_char_google_app_password
SMTP_FROM=malikarshid01430@gmail.com

# Server Cookie Security (Set to true in production HTTPS environments)
SESSION_COOKIE_SECURE=false
```

> [!IMPORTANT]
> **Generating a Google App Password:**
> 1. Log into your Google Account: **`malikarshid01430@gmail.com`**.
> 2. Enable **2-Step Verification** under **Security**.
> 3. Go to **App passwords** and generate a new password under the app name **`CarBot`**.
> 4. Copy the 16-character code directly into `SMTP_PASSWORD` in `backend/.env`.

---

## 8. Application Flowcharts

### 8.1 Overall Application Workflow

```mermaid
flowchart TD
    A[Visitor Enters CarBot Platform] --> B{Action Selected}
    B -->|View Dashboard / Gauges| C[Render Telemetry & Speedometers]
    B -->|Predict Diagnostics| D[Input RPM, Temp, Oil -> Physics Model]
    B -->|Explore Parts Marketplace| E[Search Catalog & Sort Multi-Seller Offers]
    B -->|Locate Garages| F[Geospatial Proximity Calculation & Quote Request]
    B -->|Connect With Owner| G[Inbound Contact Form Submission]
    
    D --> H[Return Health Score & Action Recommendations]
    E --> I[Shopping Cart Calculation & Order Checkout]
    F --> J[Store Service Request in Database]
    G --> K[Execute Verified Decoupled Email Pipeline]
```

### 8.2 Contact Owner Workflow

```mermaid
sequenceDiagram
    autonumber
    actor Visitor
    participant Frontend as Frontend Browser (carbot-core.js)
    participant Flask as Flask REST Controller (/api/contact)
    participant DB as SQLite Storage (contact_inquiries)
    participant Email as Email Service (services/email_service.py)
    participant Gmail as Gmail SMTP (smtp.gmail.com:587)
    actor Owner as Arshid Ahmad Malik

    Visitor->>Frontend: Fills Name, Email, Mobile, Subject, Message
    Frontend->>Frontend: Validates client inputs & honeypot
    Frontend->>Flask: POST /api/contact {JSON Payload}
    Flask->>Flask: Rate Limit Check (5 per 10 min) & Schema Validation
    Flask->>DB: INSERT inquiry (email_sent = 0)
    Flask->>Email: send_owner_contact_notification(payload)
    
    activate Email
    Email->>Gmail: Connect, STARTTLS, Authenticate & Transmit
    alt Gmail Accepts (250 OK)
        Gmail-->>Email: 250 2.0.0 OK (Accepted for delivery)
        Email-->>Flask: {success: true, delivered: true, status: 'delivered'}
        Flask->>DB: UPDATE contact_inquiries SET email_sent = 1
        Flask-->>Frontend: 201 Created {email_delivered: true}
        Frontend->>Visitor: Green Banner: "✓ Message Received: Forwarded directly to owner"
        Gmail->>Owner: Dispatches Real Email with Reply-To visitor
    else Gmail Rejects / Auth Error / Network Drop
        Gmail-->>Email: 535 BadCredentials / Disconnect
        Email-->>Flask: {success: false, delivered: false, status: 'failed'}
        Flask-->>Frontend: 201 Created {email_delivered: false}
        Frontend->>Visitor: Amber Alert: "✓ Inquiry Saved: Email pending, owner will review"
    end
    deactivate Email
```

### 8.3 Authenticated SMTP Delivery Engine

```mermaid
flowchart TD
    Start([Initiate Email Dispatch]) --> CfgCheck{SMTP Configured?}
    CfgCheck -->|No Credentials| Sim[Return status: simulated, delivered: false]
    CfgCheck -->|Credentials Present| Connect[Connect to smtp.gmail.com:587]
    
    Connect --> Ehlo1[Send Initial EHLO]
    Ehlo1 --> StartTLS[Upgrade to TLS via STARTTLS]
    StartTLS --> Ehlo2[Send Post-TLS EHLO]
    Ehlo2 --> Auth[Authenticate: server.login user, password]
    
    Auth -->|Credentials Rejected 535| AuthFail[Categorize authentication_failure -> Safe Log]
    Auth -->|Accepted 235| Transmit[Transmit Message: server.sendmail]
    
    Transmit -->|Accepted 250 2.0.0 OK| Success([Return status: delivered, delivered: true])
    Transmit -->|Address Refused / Error| SmtpFail[Log sanitized error without passwords]
    
    AuthFail --> EndFailed([Return status: failed, delivered: false])
    SmtpFail --> EndFailed
```

### 8.4 Decoupled Persistence & Status Update

```mermaid
stateDiagram-v2
    [*] --> InboundSubmission
    InboundSubmission --> PersistDraft: Commit to SQLite (email_sent = 0)
    PersistDraft --> DispatchSMTP: Trigger smtplib transaction
    
    DispatchSMTP --> ConfirmedDelivery: Gmail replies 250 OK
    DispatchSMTP --> DispatchFailed: Disconnect / Auth Error / Timeout
    
    ConfirmedDelivery --> UpdateStatusFlag: UPDATE SET email_sent = 1
    DispatchFailed --> RetainDraft: Retain inquiry with email_sent = 0
    
    UpdateStatusFlag --> [*]: Return email_delivered = true
    RetainDraft --> [*]: Return email_delivered = false
```

### 8.5 Security & Defense Flow

```mermaid
flowchart TD
    Req[Inbound HTTP Request] --> IPCheck{IP Rate Limit Exceeded?}
    IPCheck -->|Yes >= 5 per 10m| Deny429[Return HTTP 429 Rate Limit Exceeded]
    IPCheck -->|No| HoneypotCheck{Honeypot Field Populated?}
    
    HoneypotCheck -->|Yes - Bot Detected| SilentDrop[Return Fake 200 OK without DB write]
    HoneypotCheck -->|No| Validation{Schema Constraints Satisfied?}
    
    Validation -->|Invalid Format / Short Fields| Deny400[Return HTTP 400 Bad Request]
    Validation -->|Valid Payload| ParamQuery[Bind Parameters to SQLite via Prepared Query]
    
    ParamQuery --> SafeStore[Record Safely Persisted in carbot.db]
```

---

## 9. API Endpoint Documentation

CarBot exposes a clean REST API interface with standard HTTP response codes.

| Method | Endpoint | Description | Auth Required | Request Body / Parameters | Success Response |
|---|---|---|---|---|---|
| `GET` | `/api/health` | Application & database diagnostic status | None | None | `{"status": "healthy", "version": "2.4.0", "database": "SQLite (Connected)"}` |
| `GET` | `/api/owner-info` | Platform owner profile & contact details | None | None | `{"ok": true, "owner_name": "Arshid Ahmad Malik", "owner_email": "..."}` |
| `GET` | `/api/contact/reasons` | Verified dropdown contact categories | None | None | `{"ok": true, "reasons": ["General Inquiry", "Business Collaboration", ...]}` |
| `POST` | `/api/contact` | Inbound owner contact inquiry portal | None | `{"name", "email", "mobile", "subject", "reason", "message"}` | `{"ok": true, "email_delivered": true, "inquiry_id": 138}` |
| `POST` | `/api/auth/register` | Register new user account | None | `{"username", "email", "password", "full_name"}` | `{"ok": true, "user": {"id": 1, "username": "..."}}` |
| `POST` | `/api/auth/login` | Authenticate user session | None | `{"username", "password"}` | `{"ok": true, "user": {"id": 1, "username": "..."}}` |
| `GET` | `/api/auth/me` | Fetch active authenticated session | Session | None | `{"authenticated": true, "user": {...}}` |
| `POST` | `/api/auth/logout` | Terminate session | Session | None | `{"ok": true, "message": "Logged out successfully"}` |
| `GET` | `/api/cars` | List user's vehicles | Optional | None | `{"cars": [{"id": 1, "make": "Audi", "model": "RS7", ...}]}` |
| `POST` | `/api/cars` | Create new vehicle record | Optional | `{"make", "model", "year", "mileage", "engine", ...}` | `{"success": true, "id": 1}` |
| `GET` | `/api/cars/<id>` | Fetch single vehicle details | Optional | None | `{"id": 1, "make": "Audi", ...}` |
| `PUT` | `/api/cars/<id>` | Update vehicle record | Optional | `{"make", "model", "year", ...}` | `{"success": true}` |
| `DELETE`| `/api/cars/<id>` | Remove vehicle record | Optional | None | `{"success": true}` |
| `POST` | `/api/predict-engine-health`| Physics engine condition assessment | None | `{"rpm": 2500, "temperature": 92, "oil_level": 85}` | `{"health_score": 98.5, "status": "Good"}` |
| `POST` | `/api/chatbot` | Automotive troubleshooting assistant | None | `{"message": "What does code P0300 mean?"}` | `{"reply": "Code P0300 indicates a random misfire..."}` |
| `GET` | `/api/parts` | Search spare parts catalog | None | `?category=Braking&query=pad` | `{"parts": [...], "total": 12}` |
| `GET` | `/api/parts/<id>/offers`| Multi-seller offer price comparison | None | `?sort=cheapest_total` | `{"part": {...}, "offers": [...]}` |
| `GET` | `/api/workshops` | Locate nearby certified garages | None | `?city=Mumbai&service=Engine` | `{"workshops": [...], "count": 8}` |
| `POST` | `/api/service-requests`| Submit formal garage quote request | None | `{"provider_id", "vehicle_info", "problem_description", ...}` | `{"ok": true, "request_number": "SR-2026-..."}` |
| `POST` | `/api/repair-estimate` | Algorithmic labor & repair cost calculator| None | `{"job_id": "brake_pads", "luxury_brand": true, "location": "Tier 1"}` | `{"estimated_cost_inr": 4500, "hours": 2.5}` |
| `GET` | `/api/performance` | Internal telemetry ping & load monitor | None | None | `{"status": "optimal", "response_time_ms": 1.4}` |

---

## 10. Database Schema & Architecture

CarBot uses SQLite3 configured in Write-Ahead Logging (WAL) mode with foreign key enforcement.

```mermaid
erDiagram
    USERS ||--o{ CARS : owns
    USERS ||--o{ ORDERS : places
    USERS ||--o{ SERVICE_REQUESTS : creates
    USERS ||--o{ SERVICE_HISTORY : logs
    USERS ||--o{ USER_ACTIVITY : generates
    CARS ||--o{ SERVICE_HISTORY : maintains
    PARTS ||--o{ PART_OFFERS : has
    SERVICE_PROVIDERS ||--o{ SERVICE_REQUESTS : receives

    USERS {
        int id PK
        string username
        string email
        string password_hash
        string full_name
        timestamp created_at
    }

    CARS {
        int id PK
        int user_id FK
        string make
        string model
        int year
        int mileage
        string engine
        string color
        string license_plate
        string status
        int rpm
        int temperature
        int oil_level
    }

    CONTACT_INQUIRIES {
        int id PK
        string name
        string email
        string mobile
        string subject
        string reason
        string message
        string ip_address
        string user_agent
        int email_sent
        string status
        timestamp created_at
    }

    PARTS {
        string id PK
        string name
        string category
        string oem_number
        string brand
        float base_price
        float price_inr
        int in_stock
    }

    PART_OFFERS {
        int id PK
        string part_id FK
        string seller_name
        float price_inr
        float delivery_charge
        int delivery_days
        string stock_status
    }

    SERVICE_PROVIDERS {
        string id PK
        string name
        string category
        string address
        string city
        float lat
        float lng
        float rating
        int verified
    }
```

---

## 11. Verified Contact Owner Email System

The contact notification system guarantees zero phantom deliveries:

1. **Pre-Transmission Commitment:** Inbound messages are inserted into SQLite (`contact_inquiries`) with `email_sent = 0`. If network failure or invalid credentials interrupt dispatch, the visitor's record remains safe in the database.
2. **Reply-To Direct Routing:** The message includes `Reply-To: visitor@example.com`, allowing the platform owner to hit "Reply" in their email client and respond directly to the visitor.
3. **Decoupled Delivery Feedback:**
   * **Delivered (`email_delivered: true`):** SQLite updates `email_sent = 1`. Frontend displays a green confirmation badge: *"✓ Message Received: Forwarded directly to Arshid Ahmad Malik."*
   * **Saved Only (`email_delivered: false`):** SQLite leaves `email_sent = 0`. Frontend displays an amber banner: *"✓ Inquiry Saved: Email notification could not be dispatched at this time, but the owner will review your message directly from the platform."*
   * **Security Exception Redaction:** Passwords and tokens are strictly filtered out of log outputs by `_sanitize_error_message()`.

---

## 12. Testing & Quality Assurance

CarBot maintains an exhaustive automated test suite covering unit logic, REST endpoints, database models, SQL injection, XSS defense, honeypot traps, and mocked SMTP behavior.

### Running Regression Suite

```powershell
# 1. Bytecode Compilation Check
.\venv\Scripts\python.exe -m compileall -q .

# 2. Execute Full Pytest Suite
.\venv\Scripts\python.exe -m pytest -v
```

### Verified Test Run Summary

```text
============================= test session starts =============================
platform win32 -- Python 3.14.5, pytest-9.2.0, pluggy-1.7.0
rootdir: C:\Project\Carbot_Main
collected 80 items

tests/test_carbot.py (56 tests) ........................................ [ 70%]
tests/test_contact_and_email.py (11 tests) ...........                   [ 83%]
tests/test_contact_security_audit.py (7 tests) .......                   [ 92%]
tests/test_environment_and_security.py (6 tests) ......                 [100%]

============================= 80 passed in 16.55s =============================
```

---

## 13. Security Architecture & Protection Controls

* **Zero-Leak `.gitignore` Policy:** `.env`, `backend/.env`, `*.db`, `venv`, and browser cache profiles are strictly excluded from version control.
* **SQL Injection Immunity:** All database read/write queries utilize SQLite parameterized SQL bindings (`?`), eliminating SQL injection vulnerabilities.
* **XSS Sanitization:** User-generated strings are HTML-entity escaped (`escapeHtml`) on the frontend before rendering into the DOM.
* **Honeypot Anti-Spam Trap:** Hidden input `website_hp` detects automated web scrapers and returns a simulated success response without writing to the database.
* **Rate Limiting:** Sliding-window rate limiters reject brute-force attacks:
  * Inbound Contact Form: Max 5 submissions per 10-minute window per IP.
  * Authentication: Max 15 attempts per minute per IP.
* **Credential Redaction:** Error messages and debug logs pass through sanitization routines to prevent accidental leakage of App Passwords or session keys.

---

## 14. Troubleshooting Guide

| Issue | Root Cause | Solution |
|---|---|---|
| `535-5.7.8 BadCredentials` | Invalid Google App Password or standard account password used | Generate a dedicated 16-character App Password at `myaccount.google.com/security` under 2-Step Verification. Do NOT use your personal account password. |
| `SMTPServerDisconnected` | Google terminates connection immediately on 535 auth rejection | Check `SMTP_USERNAME` and `SMTP_PASSWORD` in `backend/.env`. Ensure 2-Step Verification is active on the Google account. |
| Contact form shows amber warning | Inquiry saved, but SMTP unconfigured or failed | Check server console logs. Verify `backend/.env` is present and contains valid Gmail SMTP credentials. |
| Port 5000 already in use | Stale Python or Flask instance running in background | Run `Get-Process python \| Stop-Process -Force` in PowerShell to terminate orphaned processes, then restart `python app.py`. |
| `OperationalError: database locked` | Concurrency bottleneck on SQLite | CarBot automatically enables WAL mode (`PRAGMA journal_mode=WAL;`). Ensure external SQLite browser tools are closed. |

---

## 15. Release Notes (v2.4.0)

**Release Date:** 27 November 2026  
**Status:** Stable Production Release  

### Key Upgrades in 2.4.0:
1. **End-to-End Gmail SMTP Resolution:** Diagnosed socket disconnects to Google's anti-brute-force defense; implemented authenticated STARTTLS handshakes on port 587.
2. **Decoupled Inquiry Persistence:** Guaranteed zero message loss; inquiries are committed to SQLite with `email_sent = 0` before SMTP dispatch.
3. **Truthful Frontend Reporting:** Replaced blanket success text with honest delivery indicators (`email_delivered: true` vs. `false`).
4. **App Password Sanitization:** Automated normalization of 16-character App Passwords with space stripping and error log redaction.
5. **Full Test Suite Expansion:** 80 passing automated tests covering all automotive services, security bounds, and rate limiters.

---

## 16. Future Roadmap (Planned Features)

* [ ] **OBD-II Bluetooth Streaming:** Direct real-time CAN bus telemetry ingestion via WebBluetooth API.
* [ ] **Stripe / Razorpay Payment Integration:** Checkout gateway for spare parts orders and workshop booking deposits.
* [ ] **Multi-Language Localization:** Internationalization (i18n) support for Hindi, Spanish, and German vehicle owners.
* [ ] **Service Appointment Reminders:** Automated cron service triggering preventive maintenance alerts based on odometer trends.

---

## 17. License & Attribution

This project is licensed under the terms of the **CarBot Platform Software License**. See [LICENSE](LICENSE) for complete legal terms.

Third-party dependencies (Flask, NumPy, Three.js, Leaflet.js, OpenStreetMap) remain the property of their respective copyright holders.

---

## 18. Platform Maintainer & Credits

* **Platform Owner & Lead Developer:** **Arshid Ahmad Malik**
* **Professional Credentials:** Electronics and Communication (ECE) Engineer
* **Official Contact:** [`malikarshid01430@gmail.com`](mailto:malikarshid01430@gmail.com) | `+91-9682397579`
* **Direct Communication Portal:** Available on the CarBot homepage under **Connect With the Owner**.

---
<p align="center">
  <em>CarBot Smart Automotive Intelligence Platform — Engineered for Precision, Reliability, and Security.</em>
</p>
