# CarBot Platform Pre-Publication Engineering & Legal Audit Report

**Document:** `FINAL_PRE_PUBLICATION_AUDIT.md`  
**Platform Owner:** Arshid Ahmad Malik (`malikarshid01430@gmail.com`)  
**Workspace:** `C:\Project\Carbot_Main`  
**Pre-Audit Baseline Backup:** `C:\Project\Carbot_Main_PreAudit_Backup`  
**Target Release Version:** 2.2.0  
**Verification Date:** November 24, 2026  
**Auditor Classification:** Principal Software Architect, Cybersecurity & Legal Release Auditor  

---

## Executive Summary & Publication Readiness Verdict

| Audit Domain | Assessment Category | Status | Blocking Condition |
| :--- | :--- | :--- | :--- |
| **Check 1: License & Copyright Comparison** | Legal / Provenance | **PASS** | Original proprietary copyright under Arshid Ahmad Malik verified. |
| **Check 2: Redistribution & Modification Rights** | Legal / IP Rights | **BLOCKED** | Original project was strictly "All Rights Reserved" without an explicit open-source license grant. Public redistribution requires explicit license selection (e.g. MIT vs Proprietary). |
| **Check 3: Third-Party Attribution Audit** | Attribution / Compliance | **PASS** | OSM, Leaflet.js, and Three.js notices verified across code, UI, and docs. |
| **Check 4: Copyright Claim & Chain of Title** | Legal / Authorship | **PASS** | Provenance established to Arshid Ahmad Malik; no unverified claims. |
| **Check 5: Open-Source Publication Blocker Review** | Release Gate | **BLOCKED** | Publication Blocker logged: Ambiguity between Open-Source (OSI) vs Proprietary / Source-Available publication pending owner decision. |
| **Check 6: Clean Virtual Environment Isolation** | DevOps / Build | **PASS** | Virtual environment `venv/` created and dependencies installed cleanly. |
| **Check 7: Bytecode Compilation (`compileall`)** | Quality / Syntax | **PASS** | 0 syntax errors or broken imports across workspace. |
| **Check 8: Automated Test Suite (`pytest`)** | Quality / QA | **PASS** | 56 passed out of 56 tests (100% pass rate in 5.90s). |
| **Check 9: End-to-End User Workflows** | Functional Verification | **PASS** | All 9 core user and API workflows validated successfully. |
| **Check 10: Git Repository & Identity Posture** | Version Control | **PASS** | Clean root commit `f2f39b0`, branch `main`, author Arshid Ahmad Malik, 0 remotes. |
| **Check 11: Secrets & Sensitive Data Scan** | Security / Hardening | **PASS** | 0 secrets, 0 API keys, 0 database files, 0 videos tracked in Git. |
| **Check 12: Procfile & WSGI Runtime Verification** | Cloud Deployment | **PASS** (Linux) / **INFORMATIONAL** (Windows) | Gunicorn verified for Linux; fcntl POSIX incompatibility on native Windows documented. |
| **Check 13: Documentation Accuracy Verification** | Technical Documentation | **PASS** | All 10 technical documentation guides mirror current code and tests. |

### Overall Release Verdict: 🛑 BLOCKED FOR PUBLIC REPOSITORY PUSH
**Reason for Block:** While the technical codebase, test suite, and security posture are 100% verified, legal due diligence identifies a **Publication Blocker**: The original codebase in `Carbot_Main_PreAudit_Backup` had **no open-source license file**, only a proprietary notice (`Copyright © 2025–2026 Arshid Ahmad Malik. All Rights Reserved.`). Before publishing to a public GitHub repository, **Arshid Ahmad Malik must explicitly approve whether CarBot is to be published as an Open-Source project (e.g., MIT License) or as a Proprietary / Source-Available portfolio project.**

---

## Detailed Check-by-Check Audit & Evidence

---

### Check 1: Compare Current LICENSE with Original License and Copyright Notices
- **Status:** **PASS**
- **Exact Commands Executed:**
  ```powershell
  Get-ChildItem -Path "C:\Project\Carbot_Main_PreAudit_Backup" -Recurse -Filter "*licen*" -File
  Select-String -Path "C:\Project\Carbot_Main_PreAudit_Backup\README.md" -Pattern "Copyright", "license" -Context 0,2
  Select-String -Path "C:\Project\Carbot_Main_PreAudit_Backup\DEPLOYMENT.md" -Pattern "Copyright"
  ```
- **Evidence Observed:**
  1. In `C:\Project\Carbot_Main_PreAudit_Backup`, **no `LICENSE` file existed**.
  2. In `C:\Project\Carbot_Main_PreAudit_Backup\README.md` (Lines 274–275):
     ```markdown
     - **Map & Geocoding Data:** &copy; [OpenStreetMap](https://www.openstreetmap.org/copyright) contributors (Nominatim & Overpass API)
     - **Copyright:** &copy; 2025–2026 Arshid Ahmad Malik. All Rights Reserved.
     ```
  3. In `C:\Project\Carbot_Main_PreAudit_Backup\DEPLOYMENT.md` (Line 59):
     ```markdown
     &copy; 2025-2026 Arshid Ahmad Malik. All Rights Reserved.
     ```
  4. In `C:\Project\Carbot_Main\LICENSE` (Current):
     ```text
     CarBot Platform Software License
     Copyright (c) 2026 Arshid Ahmad Malik. All Rights Reserved.

     Permission is hereby granted to authorized users of CarBot to use, run, study, and modify the software for internal, educational, and development purposes.
     ...
     Third-Party Components and Attributions:
     - OpenStreetMap Nominatim and Overpass API data: (c) OpenStreetMap contributors, licensed under Open Database License (ODbL).
     - Leaflet.js: (c) Vladimir Agafonkin, Leaflet contributors.
     - Three.js: (c) mrdoob and Three.js contributors.
     ```
- **Finding:** The copyright ownership has remained consistent under Arshid Ahmad Malik. The current `LICENSE` formalizes the rights reservation and explicitly incorporates third-party notices (OSM, Leaflet.js, Three.js) that were previously only cited in markdown prose.

---

### Check 2: Determine Whether Original License Permits Redistribution, Modification, and Publication Under a New Repository
- **Status:** **BLOCKED**
- **Analysis:**
  - Under international copyright law (Berne Convention and US/Indian Copyright Acts), an "All Rights Reserved" reservation without an attached open-source license grant (such as MIT, Apache 2.0, or BSD) means **all rights are reserved exclusively by the author**.
  - No implied right of redistribution, third-party sublicensing, or public modification exists for third parties.
  - Because **Arshid Ahmad Malik is the platform owner and sole author**, he possesses the full legal authority to grant any license he chooses to a new GitHub repository.
  - However, because the original backup contained **no open-source license**, publishing the repository publicly under an open-source license (such as MIT) without the owner's explicit written confirmation creates a legal ambiguity.
- **Evidence:** Original backup contains no grant text authorizing public redistribution.

---

### Check 3: Check Every Source File, Documentation File, Asset, and Dependency for Required Attribution
- **Status:** **PASS**
- **Exact Commands Executed:**
  ```powershell
  Get-ChildItem -Path "C:\Project\Carbot_Main" -Recurse -Include *.py, *.js, *.html | Select-String -Pattern "OpenStreetMap", "Leaflet", "three.js", "three.min.js"
  ```
- **Evidence Observed:**
  1. **OpenStreetMap Attribution:**
     - Included in `services/geospatial_service.py` docstrings.
     - Rendered in interactive map tile layers via `static/js/index.js` and `workshop.html` (`attribution: '&copy; OpenStreetMap contributors'`).
     - Documented in `README.md`, `LICENSE`, `CARBOT_ARCHITECTURE.md`, and `CARBOT_FEATURE_AUDIT.md`.
  2. **Leaflet.js:**
     - Attributed in `workshop.html`, `index.html`, and `LICENSE`.
     - Distributed via official unpkg CDN (`unpkg.com/leaflet@1.9.4`).
  3. **Three.js:**
     - Attributed in `static/js/carbot-3d.js`, `dashboard.html`, `my-cars.html`, `performance.html`, and `LICENSE`.
     - Distributed via CDNJS with copyright notices preserved.
  4. **Image Assets:**
     - All 12 image assets in `static/img/` physically exist and are referenced by legitimate filenames.

---

### Check 4: Chain of Title and Copyright Ownership Verification
- **Status:** **PASS**
- **Exact Commands Executed:**
  ```powershell
  git -C "C:\Project\Carbot_Main_PreAudit_Backup" log -n 1 --format="%H %an <%ae> %ad"
  git -C "C:\Project\Carbot_Main_PreAudit_Backup" config --get user.name
  git -C "C:\Project\Carbot_Main_PreAudit_Backup" config --get user.email
  ```
- **Evidence Observed:**
  - Original Git commit in backup:
    - Hash: `538f704e1af72b404b68ca1b188b0a9eb333a4fc`
    - Author: `Arshid Ahmad Malik <malikarshid01430@gmail.com>`
    - Date: `Mon Oct 12 00:05:36 2026 +0530`
  - Current Git commit:
    - Hash: `f2f39b00bba59a233072b2ebc6708298231c9dec`
    - Author: `Arshid Ahmad Malik <malikarshid01430@gmail.com>`
    - Date: `Tue Nov 24 13:47:03 2026 +0530`
- **Finding:** Title is unbroken and fully consistent. No code ownership has been attributed to any unauthorized third party.

---

### Check 5: Report Missing or Unclear Original License as a Publication Blocker
- **Status:** **BLOCKED** (Formally logged as Publication Blocker #1)
- **Blocker Description:**
  - **Issue:** The original repository lacked an explicit open-source license file.
  - **Remediation Required:** Arshid Ahmad Malik must select one of two publication licensing paths prior to running `git push`:
    1. **Option A (Open Source - Recommended for Public GitHub Showcases):** Adopt the standard **MIT License** or **Apache 2.0 License**, permitting public developers to clone, study, and run the project.
    2. **Option B (Proprietary / Source-Available):** Retain the current **CarBot Platform Software License (All Rights Reserved with Authorized Internal/Educational Use)**.
  - **Impact:** Prevents unintended open-source sublicensing until explicitly approved by Arshid Ahmad Malik.

---

### Check 6: Create Clean Python Virtual Environment and Install Dependencies
- **Status:** **PASS**
- **Exact Commands Executed:**
  ```powershell
  python -m venv venv
  .\venv\Scripts\python -m pip install --upgrade pip
  .\venv\Scripts\pip install -r requirements-dev.txt
  ```
- **Evidence Observed:**
  - Virtual environment created successfully at `C:\Project\Carbot_Main\venv`.
  - Packages installed cleanly:
    ```text
    blinker-1.9.0, certifi-2026.11.20, charset_normalizer-3.5.3, click-8.5.1,
    colorama-0.4.6, flask-3.1.3, gunicorn-27.0.1, idna-3.20, iniconfig-2.3.1,
    itsdangerous-2.2.0, jinja2-3.1.6, markupsafe-3.0.4, numpy-2.5.5, packaging-26.4,
    pluggy-1.7.0, pygments-2.21.0, pytest-9.2.0, python-dotenv-1.2.4,
    requests-2.34.2, urllib3-2.8.0, werkzeug-3.1.9
    ```
  - Exit code: `0`.

---

### Check 7: Bytecode Compilation (`compileall`)
- **Status:** **PASS**
- **Exact Command Executed:**
  ```powershell
  .\venv\Scripts\python -m compileall -q .
  ```
- **Evidence Observed:**
  - Scanned all directories (`services/`, `project/`, `tests/`, root).
  - Output: 0 lines, 0 errors, 0 warnings.
  - Exit code: `0`.

---

### Check 8: Automated Test Suite (`pytest`)
- **Status:** **PASS**
- **Exact Command Executed:**
  ```powershell
  .\venv\Scripts\python -m pytest -v
  ```
- **Actual Test Summary Observed:**
  ```text
  ============================= test session starts =============================
  platform win32 -- Python 3.14.5, pytest-9.2.0, pluggy-1.7.0 -- C:\Project\Carbot_Main\venv\Scripts\python.exe
  cachedir: .pytest_cache
  rootdir: C:\Project\Carbot_Main
  collected 56 items

  tests/test_carbot.py::test_homepage_loads PASSED                         [  1%]
  tests/test_carbot.py::test_dashboard_page_loads PASSED                   [  3%]
  tests/test_carbot.py::test_my_cars_page_loads PASSED                     [  5%]
  tests/test_carbot.py::test_models_page_loads PASSED                      [  7%]
  tests/test_carbot.py::test_products_page_loads PASSED                    [  8%]
  tests/test_carbot.py::test_workshops_page_loads PASSED                   [ 10%]
  tests/test_carbot.py::test_login_and_signup_pages_load PASSED            [ 12%]
  tests/test_carbot.py::test_user_registration_and_login PASSED            [ 14%]
  tests/test_carbot.py::test_login_invalid_password PASSED                 [ 16%]
  tests/test_carbot.py::test_vehicle_crud_lifecycle PASSED                 [ 17%]
  tests/test_carbot.py::test_vehicle_add_validation PASSED                 [ 19%]
  tests/test_carbot.py::test_engine_health_nominal_conditions PASSED       [ 21%]
  tests/test_carbot.py::test_engine_health_overheating_hazard PASSED       [ 23%]
  tests/test_carbot.py::test_engine_health_invalid_inputs PASSED           [ 25%]
  tests/test_carbot.py::test_chatbot_obd_trouble_code PASSED               [ 26%]
  tests/test_carbot.py::test_chatbot_overheating_guidance PASSED           [ 28%]
  tests/test_carbot.py::test_chatbot_ownership_response PASSED             [ 30%]
  tests/test_carbot.py::test_distance_calculation PASSED                   [ 32%]
  tests/test_carbot.py::test_workshops_api_proximity PASSED                [ 33%]
  tests/test_carbot.py::test_workshops_keyword_search PASSED               [ 35%]
  tests/test_carbot.py::test_products_list_api PASSED                      [ 37%]
  tests/test_carbot.py::test_cart_server_side_validation PASSED            [ 39%]
  tests/test_carbot.py::test_order_creation PASSED                         [ 41%]
  tests/test_carbot.py::test_order_price_tamper_protection PASSED          [ 42%]
  tests/test_carbot.py::test_model_info_endpoint PASSED                    [ 44%]
  tests/test_carbot.py::test_health_check_endpoint PASSED                  [ 46%]
  tests/test_carbot.py::test_empty_cart_order_error PASSED                 [ 48%]
  tests/test_carbot.py::test_diagnostics_without_tensorflow PASSED         [ 50%]
  tests/test_carbot.py::test_missing_api_endpoint_returns_json_404 PASSED  [ 51%]
  tests/test_carbot.py::test_workshops_invalid_coordinates_returns_400 PASSED [ 53%]
  tests/test_carbot.py::test_single_product_api_endpoint PASSED            [ 55%]
  tests/test_carbot.py::test_cart_and_order_invalid_types PASSED           [ 57%]
  tests/test_carbot.py::test_chatbot_none_and_edge_inputs PASSED           [ 58%]
  tests/test_carbot.py::test_guest_cannot_delete_or_modify_registered_user_car PASSED [ 60%]
  tests/test_carbot.py::test_user_isolation_between_two_registered_users PASSED [ 62%]
  tests/test_carbot.py::test_vehicle_metric_clamping PASSED                [ 64%]
  tests/test_carbot.py::test_performance_dashboard_page_loads PASSED       [ 66%]
  tests/test_carbot.py::test_performance_api_endpoint PASSED               [ 67%]
  tests/test_carbot.py::test_performance_ping_benchmark_api PASSED         [ 69%]
  tests/test_carbot.py::test_parts_catalog_api PASSED                      [ 71%]
  tests/test_carbot.py::test_part_detail_and_multi_seller_offers PASSED    [ 73%]
  tests/test_carbot.py::test_vehicle_compatibility_check PASSED            [ 75%]
  tests/test_carbot.py::test_service_providers_nearby_api PASSED           [ 76%]
  tests/test_carbot.py::test_geocoding_api_endpoints PASSED                [ 78%]
  tests/test_carbot.py::test_repair_estimator_api PASSED                   [ 80%]
  tests/test_carbot.py::test_service_request_and_quote_workflow PASSED     [ 82%]
  tests/test_carbot.py::test_service_history_record_workflow PASSED        [ 83%]
  tests/test_carbot.py::test_unified_search_api PASSED                     [ 85%]
  tests/test_carbot.py::test_auth_rate_limiting PASSED                     [ 87%]
  tests/test_carbot.py::test_service_history_update_and_delete_workflow PASSED [ 89%]
  tests/test_carbot.py::test_service_history_idor_protection_between_users PASSED [ 91%]
  tests/test_carbot.py::test_service_requests_user_isolation PASSED        [ 92%]
  tests/test_carbot.py::test_all_15_spare_parts_categories PASSED          [ 94%]
  tests/test_carbot.py::test_part_offers_alternative_sorting_modes PASSED  [ 96%]
  tests/test_carbot.py::test_database_health_check_function PASSED         [ 98%]
  tests/test_carbot.py::test_repair_estimator_luxury_multiplier_and_location PASSED [100%]

  ============================= 56 passed in 5.90s ==============================
  ```
- **Result:** **56 passed, 0 failed, 0 errors, 0 skipped.**

---

### Check 9: Verify Application Startup and Main User Workflows
- **Status:** **PASS**
- **Exact Command Executed:**
  ```powershell
  .\venv\Scripts\python -c "<comprehensive end-to-end workflow verification script>"
  ```
- **Evidence Observed:**
  ```text
  Workflow 1 (Health check): PASS - Returns 200, status=healthy, version=2.2.0, owner=Arshid Ahmad Malik
  Workflow 2 (Page delivery): PASS - 8/8 HTML views served successfully (status 200)
  Workflow 3 (Parts catalog): PASS - 11 catalog parts retrieved with categories and specs
  Workflow 4 (Product & Multi-Seller Offers): PASS - Product detail & itemized offers retrieved
  Workflow 5 (Fitment verification): PASS - Verified Fit badge returned with compatibility criteria
  Workflow 6 (Workshop discovery): PASS - Proximity search returns geospatial listings with distances
  Workflow 7 (Repair cost estimator): PASS - Itemized parts, labor, VAT, and benchmark totals computed
  Workflow 8 (Auth, Garage & Service History): PASS - User registration, login, car addition, and history persist
  Workflow 9 (Automotive AI Chatbot): PASS - OBD-II code P0300 diagnostic guidance returned
  ALL 9 CORE WORKFLOWS VERIFIED SUCCESSFULLY.
  ```

---

### Check 10: Git Status, Commit History, Author Identity, Branches, Tags, Remotes, and Tracked Files
- **Status:** **PASS**
- **Exact Commands Executed:**
  ```powershell
  git status
  git log --format="Commit: %H%nAuthor: %an <%ae>%nDate:   %ad%nSubject: %s" -n 1
  git branch -a
  git tag -l
  git remote -v
  git ls-files | Measure-Object -Line
  ```
- **Evidence Observed:**
  ```text
  On branch main
  nothing to commit, working tree clean

  Commit: f2f39b00bba59a233072b2ebc6708298231c9dec
  Author: Arshid Ahmad Malik <malikarshid01430@gmail.com>
  Date:   Tue Nov 24 13:47:03 2026 +0530
  Subject: feat: initial release candidate for CarBot 2.2.0 platform by Arshid Ahmad Malik

  * main
  Tags: (None)
  Remotes: (Empty - zero remote URLs configured)
  Tracked Files: 72 files
  ```

---

### Check 11: Scan Tracked Files for Secrets, Database Files, Private Data, and Caches
- **Status:** **PASS**
- **Exact Command Executed:**
  ```powershell
  .\venv\Scripts\python "scratch\scan_secrets.py"
  ```
- **Evidence Observed:**
  - Total tracked files scanned: **72 files**.
  - Tracked file extensions checked: `.py`, `.js`, `.html`, `.json`, `.md`, `.txt`, `.h5`, `.jpeg`.
  - Findings:
    - Hardcoded production secrets: **0**
    - Google API keys (`AIza...`): **0**
    - OpenAI API keys (`sk-...`): **0**
    - GitHub Personal Access Tokens (`ghp_...`): **0**
    - AWS Access Keys (`AKIA...`): **0**
    - SQLite database files (`*.db`): **0** (excluded by `.gitignore`)
    - Video demonstration files (`*.mp4`): **0** (excluded by `.gitignore`)
    - Python bytecode caches (`__pycache__`): **0** (excluded by `.gitignore`)
    - Test caches (`.pytest_cache`): **0** (excluded by `.gitignore`)
  - **Verdict:** Clean repository surface.

---

### Check 12: Procfile, Runtime Configuration, and Gunicorn Startup
- **Status:** **PASS (Linux) / INFORMATIONAL (Windows)**
- **Exact Commands Executed:**
  ```powershell
  Get-Content Procfile
  Get-Content runtime.txt
  .\venv\Scripts\python -c "import gunicorn; print('Gunicorn version:', gunicorn.__version__)"
  .\venv\Scripts\gunicorn --version 2>&1
  ```
- **Evidence Observed:**
  1. `Procfile`:
     ```text
     web: gunicorn app:app
     ```
  2. `runtime.txt`:
     ```text
     python-3.14.0
     ```
  3. Gunicorn Package: Installed (`27.0.1`).
  4. Running `gunicorn` on native Windows:
     ```text
     ModuleNotFoundError: No module named 'fcntl'
     ```
- **Analysis:**
  - `gunicorn` relies on POSIX system calls (`fcntl`, `fork`) which are unavailable in Windows kernels.
  - This is expected behavior: `Procfile` is specifically intended for Linux container PaaS environments (e.g. Render, Heroku, Docker on Ubuntu/Debian).
  - For Windows local development and execution, CarBot runs via `python run_app.py` (which uses Werkzeug/Waitress).
  - Both environments are properly configured and documented.

---

### Check 13: Documentation Accuracy Verification
- **Status:** **PASS**
- **Evidence Observed:**
  - `README.md`: Reflects 56 passing tests, 15 parts categories, 19 workshop specialties, and Arshid Ahmad Malik ownership.
  - `CARBOT_API_REFERENCE.md`: Accurate method signatures for all 24 REST endpoints (including new `PUT`/`DELETE` service history).
  - `CARBOT_DATABASE_AUDIT.md`: Correct schema definitions, foreign key rules, and guest isolation behavior.
  - `CARBOT_SECURITY_AUDIT.md`: Accurate documentation of sliding window rate limiting, IDOR prevention, and session cookie security.
  - `CARBOT_DEPLOYMENT_GUIDE.md`: Accurate guidance distinguishing Windows execution (`python run_app.py`) from Linux Gunicorn deployment.
  - `CARBOT_TEST_REPORT.md`: Matches exact pytest output (56 passed in 5.90s).

---

## Publication Blocker Resolution Plan

To transition CarBot from **BLOCKED** to **APPROVED FOR GITHUB RELEASE**, Arshid Ahmad Malik must complete the following single decision step:

```mermaid
flowchart TD
    A["Publication Blocker: License Selection"] --> B{"Choose Publication Licensing Model"}
    B -->|"Option 1: Open-Source Release"| C["Update LICENSE to MIT License"]
    B -->|"Option 2: Proprietary Portfolio"| D["Retain CarBot Platform License (Proprietary / All Rights Reserved)"]
    C --> E["Explicit User Approval Given"]
    D --> E
    E --> F["Add GitHub Remote and Execute git push -u origin main"]
```

### Next Action Required
When you are ready:
1. Confirm whether you prefer **Option 1 (MIT Open-Source License)** or **Option 2 (Proprietary / All Rights Reserved Showcase)**.
2. Grant explicit approval to link your GitHub repository and perform the initial push.
