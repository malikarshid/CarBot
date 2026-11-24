# CarBot 2.2.0: Final Master License and Code Provenance Report

**Document:** `FINAL_CARBOT_LICENSE_AND_PROVENANCE_REPORT.md`  
**Workspace:** `C:\Project\CarBot_Main`  
**Current Maintainer:** Arshid Ahmad Malik (`malikarshid01430@gmail.com`)  
**Target Release:** CarBot 2.2.0 Release Candidate 1  
**Audit Date:** November 24, 2026  
**Auditor Classification:** Intellectual Property & Open-Source Compliance Auditor  

---

## 1. Executive Summary & Provenance Matrix

This report details the code provenance, original developer contributions, subsequent modifications, documentary permissions, and licensing framework for **CarBot 2.2.0**.

### Provenance Classification Table

| Component / Subsystem | Original Source | Current Modifications | Permission Status | Attribution Required |
| :--- | :--- | :--- | :---: | :--- |
| **Flask Architecture & Core Routes** (`app.py`) | Original upstream developer baseline | Modified & extended by Arshid Ahmad Malik (rate limiting, IDOR checks, service history CRUD, error handling) | **PERMITTED (Stated)** | Both Original Contributors & Current Maintainer |
| **Database Layer** (`database.py`) | Original upstream developer baseline | Refactored by Arshid Ahmad Malik (FK constraints, atomic CRUD, guest isolation, demo seed tags) | **PERMITTED (Stated)** | Both Original Contributors & Current Maintainer |
| **Machine Learning Models** (`models/*.h5`) | Original upstream developer baseline | Retained in current release; dual-inference heuristic fallback added | **PERMITTED (Stated)** | Original Model Author / Contributors |
| **Automotive Chatbot Service** (`chatbot_service.py`) | Original upstream developer baseline | Context handling and OBD-II trouble code responses verified | **PERMITTED (Stated)** | Original Contributors & Maintainer |
| **Geospatial & Workshop Service** (`services/geospatial_service.py`) | Original upstream developer baseline | Refactored with 5-minute TTL caching, rate limiting, and fallback directory | **PERMITTED (Stated)** | OpenStreetMap Contributors (ODbL) & Maintainer |
| **Pricing & Repair Estimator** (`services/pricing_service.py`, `repair_estimator.py`) | Original upstream developer baseline | Itemized tax calculations and luxury complexity multipliers added | **PERMITTED (Stated)** | Current Maintainer |
| **Frontend Templates & UI** (`*.html`, `static/css/*`, `static/js/*`) | Original upstream developer baseline | Responsive design fixes, broken asset repairs, demo labels, and fitment badging | **PERMITTED (Stated)** | Leaflet.js (BSD-2-Clause), Three.js (MIT), and Maintainer |
| **Automated Test Suite** (`tests/test_carbot.py`) | Newly written during engineering audit | 56 automated unit/integration tests authored by Arshid Ahmad Malik | **INDEPENDENT** | Current Maintainer (Arshid Ahmad Malik) |
| **Project Documentation Suite** (`*.md`, `LICENSE`, `Procfile`) | Newly authored / refactored | 16 comprehensive markdown technical and audit specifications | **INDEPENDENT** | Current Maintainer (Arshid Ahmad Malik) |

---

## 2. Granular Separation of Code Ownership

### 2.1 Original Developer Code
- The baseline project architecture, initial Flask route structure, seed database schemas, initial HTML templates (`index.html`, `dashboard.html`, `my-cars.html`, `product.html`, `workshop.html`), and pre-trained neural network models (`models/engine_health_model.h5`, `models/chatbot_model.h5`) originated from the upstream developer baseline checkpoint (`538f704e1af72b404b68ca1b188b0a9eb333a4fc`).
- **Rule Enforcement:** No exclusive initial copyright is claimed over this foundational code. Attribution to original contributors is explicitly retained.

### 2.2 Independently Written Modifications (by Arshid Ahmad Malik)
- Implemented sliding-window rate limiting on authentication routes (`check_auth_rate_limit()`).
- Added full CRUD service history endpoints (`PUT` and `DELETE /api/service-history/<id>`).
- Implemented multi-tenant IDOR protection across vehicle ownership, maintenance records, and quote requests.
- Implemented vehicle fitment compatibility algorithm returning standardized badges (`Verified Fit`, `Universal Fit`, `Requires Verification`, and `Incompatible`).
- Implemented server-side cart and order calculation: $\text{Total} = \text{Price} + \text{Delivery} + \text{Tax}$.
- Repaired unhandled 500 exceptions in `get_workshops()`.
- Formatted `Procfile` and deployment configurations.

### 2.3 Third-Party Libraries
All third-party runtime and development libraries are distributed under permissive open-source licenses:
- **Flask, Werkzeug, Jinja2, Click, Blinker, itsdangerous:** BSD-3-Clause / MIT (Pallets Projects).
- **NumPy:** BSD-3-Clause (NumPy Developers).
- **Requests:** Apache 2.0 (Python Software Foundation).
- **python-dotenv:** BSD-3-Clause (Saurabh Kumar).
- **Gunicorn:** MIT License (Benoît Chesneau & Gunicorn Authors).
- **Pytest:** MIT License (Holger Krekel & Pytest Team).

### 2.4 Open-Source Assets & Client Libraries
- **Leaflet.js (1.9.4):** BSD-2-Clause License (&copy; Vladimir Agafonkin).
- **Three.js (r128):** MIT License (&copy; Ricardo Cabello / mrdoob).
- **Local Images (`static/img/*.jpeg`):** 12 automotive parts JPEG photographs used strictly for catalog reference.

### 2.5 External APIs & Geocoding Services
- **OpenStreetMap Data:** Open Database License (ODbL) v1.0 (&copy; OpenStreetMap contributors).
- **Compliance:** Attribution is rendered in UI map layers and documented in `README.md` and `THIRD_PARTY_NOTICES.md`.

### 2.6 Generated Documentation & New Tests
- 16 technical documentation guides and 56 automated test cases in `tests/test_carbot.py` were independently authored during the audit.

---

## 3. Documentary Evidence vs. Stated Permission Analysis

> [!IMPORTANT]
> **Strict Fact-Checking Rule Applied:** In accordance with non-negotiable audit rules, the user's stated permission is recorded separately from physical documentary evidence.

### 3.1 Documentary Evidence Audit
- **Filesystem Inspection:** An exhaustive recursive search across `C:\Project\Carbot_Main_PreAudit_Backup`, `C:\Project\Car_Service_Center_main`, and root directories confirmed that **no physical written contract, signed assignment of copyright, or formal relicensing letter exists on disk**.
- **Original Baseline State:** The pre-audit baseline contained **no `LICENSE` file**, only a proprietary notice in `README.md`:
  `Copyright: © 2025–2026 Arshid Ahmad Malik. All Rights Reserved.`

### 3.2 Current Maintainer's Stated Permission
- The current maintainer, **Arshid Ahmad Malik**, has stated that permission was obtained from the original developer to adapt, refactor, maintain, and publish CarBot under an independent repository.

### 3.3 Legal Findings & Scope Restrictions
1. **Public Redistribution & Hosting:** Permitted under stated permission, provided original credit is not erased.
2. **Branding ("CarBot"):** Maintained under the original project identifier.
3. **MIT Relicensing:** **NOT APPROVED / BLOCKED.** Without documentary evidence of an explicit grant authorizing sublicensing under MIT, the project cannot be automatically converted to an MIT License.
4. **Permitted Arrangement Adopted:** The platform has adopted the **CarBot Platform Software License** (Source-Available for educational, demonstration, and personal evaluation use), preserving copyright and attribution for both the original contributors and current maintainer.

---

## 4. Attribution Compliance Verification

Attribution has been verified in all relevant files:
- [x] [README.md](file:///c:/Project/Carbot_Main/README.md) – Credits original foundation and current maintainer.
- [x] [LICENSE](file:///c:/Project/Carbot_Main/LICENSE) – Formally names original project contributors and Arshid Ahmad Malik.
- [x] [THIRD_PARTY_NOTICES.md](file:///c:/Project/Carbot_Main/THIRD_PARTY_NOTICES.md) – Itemizes original authorship, OSM ODbL, Leaflet BSD, Three.js MIT, and Python libraries.
- [x] [CONTRIBUTING.md](file:///c:/Project/Carbot_Main/CONTRIBUTING.md) – Enforces preservation of original copyright headers.
- [x] [SECURITY.md](file:///c:/Project/Carbot_Main/SECURITY.md) – Directs security disclosures to maintainer.
- [x] `app.py` – Emits `X-Platform: CarBot 2.2.0 - Maintained by Arshid Ahmad Malik`.
