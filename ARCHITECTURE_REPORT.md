# CarBot 2.3.0: Complete Project Architecture & Transformation Report

**Platform Owner & Architect:** Arshid Ahmad Malik  
**Profession:** Electronics and Communication (ECE) Engineer  
**Position:** Platform Owner & Lead Developer  
**Repository Directory:** `C:\Project\Carbot_Main`  
**Current Release:** CarBot 2.3.0 Production Release Candidate  
**Date:** November 2026  

---

## 1. System Overview & Technology Stack

CarBot is an end-to-end full-stack automotive platform engineered with Python, Flask, SQLite, and vanilla modern ES6+/CSS3. It features real-time OBD-II vehicle telemetry simulation, AI-driven diagnostics, a 15-category spare parts catalog with multi-vendor price comparison, a 19-category automotive service provider directory with geospatial proximity search, vehicle digital service logs, and live server performance monitoring.

```mermaid
graph TD
    Client["Client Web Browser (Desktop / Mobile / Tablet)"]
    WebTheme["Design System & Theme Engine (Dark / Light / Warm)"]
    
    subgraph Frontend["Frontend Layer (HTML5 / CSS3 / ES6+)"]
        Pages["9 Core Pages (Index, Dashboard, Garage, Catalog, Workshops, etc.)"]
        Modals["Accessible Modals & Dynamic Drawers"]
        ToastSys["Global Toast Notification System"]
        OwnerForm["Connect With the Owner Interactive Form"]
    end

    subgraph Backend["Backend Application Layer (Flask 3.1 WSGI)"]
        AppRoutes["Route Handlers (Page & API Endpoints)"]
        AuthLimiter["Sliding-Window Rate Limiter & Security Headers"]
        EmailSvc["Email Notification Service (SMTP / Transactional)"]
        DiagEngine["Rule-Based & ML Diagnostics Engine"]
        GeoSvc["Haversine Geospatial Proximity Service"]
    end

    subgraph DataLayer["Persistence Layer (SQLite 3)"]
        DBUsers["Users & Auth Credentials (Werkzeug Scrypt)"]
        DBCars["Garage Vehicles & Telemetry Baseline"]
        DBParts["Spare Parts & Multi-Seller Price Offers"]
        DBProviders["Service Workshops & Geo-Coordinates"]
        DBHistory["Digital Vehicle Service Records"]
        DBQuotes["Service & Repair Quote Requests"]
        DBContact["Contact Inquiries & Audit Log (New)"]
    end

    Client --> Frontend
    Frontend --> Backend
    Backend --> DataLayer
```

---

## 2. Directory & Workspace Structure

```
C:\Project\Carbot_Main\
├── app.py                     # Main Flask Application & Central API Router
├── database.py                # Database Initialization, Connection Context & ORM Helpers
├── database_data.py           # Seed Data for 15 Spare Parts & 19 Service Categories
├── catalog_data.py            # In-Memory Backup Catalog & Workshop Geo-Search
├── engine_diagnostics.py      # Telemetry & Diagnostic Trouble Code Evaluation
├── chatbot_service.py         # Automotive Assistant Knowledge Base & Rule Engine
├── services/                  # Dedicated Backend Domain Services
│   ├── geospatial_service.py  # Lat/Lng Distance Calculations & Radius Filters
│   ├── pricing_service.py     # Multi-Seller Offer Sorting & Best Value Algorithms
│   ├── repair_estimator.py    # Industry Standard Labor & Parts Estimation
│   └── email_service.py       # (New) Secure Transactional Email Notification Service
├── static/                    # Frontend Assets
│   ├── css/
│   │   ├── carbot-theme.css   # Core Design System, Design Tokens & Component Styles
│   │   └── ...
│   ├── js/
│   │   ├── app.js             # Shared Navigation, Global Theme & Toast Engine
│   │   ├── dashboard.js       # Real-Time Telemetry & SVG Gauges
│   │   ├── my-cars.js         # Garage CRUD & Service History Workflow
│   │   ├── products.js        # Catalog Filters, Cart Drawer & Price Comparison
│   │   └── workshops.js       # Leaflet Map, Geocoding & Quote Request Modal
│   └── img/                   # Automotive Imagery, Icons & Fallbacks
├── templates/ (HTML files in root)
│   ├── index.html             # Homepage, Hero, Showcase & Owner Contact
│   ├── dashboard.html         # Live Engine Telemetry & Health Gauges
│   ├── my-cars.html           # Garage Vehicle Management & Service Logs
│   ├── models.html            # 3D Vehicle Showcase & Specification Comparisons
│   ├── product.html           # 15-Category Spare Parts Marketplace
│   ├── workshop.html          # 19-Category Verified Workshop Directory
│   ├── performance.html       # Server Telemetry, System Health & Ping Benchmarks
│   ├── login.html             # Secure User Authentication
│   └── signup.html            # User Registration & Password Strength
├── tests/                     # Automated Test Suite (Pytest)
│   ├── test_carbot.py         # 56 Automated Tests (100% Pass)
│   └── test_contact_and_email.py # (New) Contact Validation & Email Delivery Tests
├── carbot.db                  # SQLite Production/Staging Database
└── backups/                   # Automated Pre-Transformation Database Backups
```

---

## 3. Database Schema Overview

| Table Name | Primary Key | Description & Relationships |
| :--- | :--- | :--- |
| `users` | `id` (INTEGER) | User accounts with email uniqueness and scrypt password hashing. |
| `cars` | `id` (INTEGER) | User vehicles with live RPM, coolant temp, oil level, and specs (`user_id` FK). |
| `parts` | `id` (TEXT) | 15 automotive categories, OEM numbers, warranty, and compatibility matrix. |
| `part_offers` | `id` (INTEGER) | Multi-seller pricing, seller ratings, condition, delivery charge (`part_id` FK). |
| `service_providers` | `id` (TEXT) | 19 workshop categories with geo-coordinates (lat/lng), ratings, and specialties. |
| `service_requests` | `id` (INTEGER) | User quote inquiries sent to verified workshop providers (`user_id` FK). |
| `service_history` | `id` (INTEGER) | Digital logbook of maintenance records, costs, and invoices (`car_id` FK). |
| `orders` | `id` (INTEGER) | E-commerce orders for parts catalog items (`user_id` FK). |
| `contact_inquiries` | `id` (INTEGER) | **(New)** Inbound messages to the platform owner with rate-limit and status tracking. |
| `user_activity` | `id` (INTEGER) | **(New)** Audit log for user authentication and administrative actions. |
| `app_settings` | `key` (TEXT) | **(New)** Key-value dynamic platform configurations and runtime flags. |

---

## 4. Key Transformation Objectives

1. **Design System & Visual Identity:** Standardize all typography, padding, margins, card depths, and glassmorphism across every page using a strict 4px–80px spacing scale.
2. **"Connect With the Owner" Feature:** Implement a dedicated, luxury-styled contact card and interactive form on the homepage and shared navigation, validated by server-side schemas and backed by transactional email notifications.
3. **Email Notification Engine:** Build a modular `services/email_service.py` that transmits well-formatted HTML and plain-text emails to `OWNER_EMAIL`, setting visitor email as `Reply-To` and preventing secret leaks.
4. **Form & Accessibility Compliance:** Ensure 100% accessible labels, ARIA attributes, semantic buttons, and keyboard navigation across all 9 pages.
5. **Quality Assurance:** Expand the 56 existing pytest unit and integration tests to cover the new contact, email, and database models.
