# CarBot Changelog

All notable changes to the **CarBot** platform are documented in this file.

The project follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [2.2.0] - 2026-11-24

### Release Candidate 1 (Engineered & Audited by Arshid Ahmad Malik)

#### Added
- **Multi-Seller Marketplace Transparency:** Itemized multi-seller offer comparisons with explicit benchmark demonstration badges (`is_demo_seed = True`).
- **Vehicle Compatibility Badging:** Four standardized fitment badges (`Verified Fit`, `Universal Fit`, `Requires Verification`, and `Incompatible`) with explicit VIN guidance on high-precision engine/brake components.
- **Service History CRUD:** Added `PUT /api/service-history/<id>` and `DELETE /api/service-history/<id>` with atomic database transactions.
- **Strict Anti-IDOR Authorization:** Ownership checks on service history creation, modification, and retrieval preventing cross-tenant access.
- **Guest vs. User Request Isolation:** Segregated guest quotes (`user_id IS NULL`) from authenticated user accounts on `/api/service-requests`.
- **Authentication Rate Limiting:** Added in-memory sliding-window rate limiting on `/api/auth/login` and `/api/auth/register` (15 requests/min per IP, returning HTTP 429).
- **Comprehensive Automated Test Suite:** Expanded `tests/test_carbot.py` to **56 passing test cases** across all core workflows, diagnostics, geospatial services, and security rules.
- **Full Engineering Documentation Suite:** Produced `CARBOT_ARCHITECTURE.md`, `CARBOT_API_REFERENCE.md`, `CARBOT_DATABASE_AUDIT.md`, `CARBOT_SECURITY_AUDIT.md`, `CARBOT_FEATURE_AUDIT.md`, `CARBOT_TEST_REPORT.md`, `CARBOT_DEPLOYMENT_GUIDE.md`, and `THIRD_PARTY_NOTICES.md`.

#### Fixed
- **Workshops Route Exception:** Fixed unhandled 500 runtime error in `get_workshops()` by adding proper JSON error responses in the exception block.
- **Dependency Specification:** Pinned `requests>=2.31.0` in `requirements.txt` to resolve missing dependency for `services/geospatial_service.py`.
- **Broken Image Fallback:** Resolved broken `/static/images/parts/placeholder.jpg` fallback in `product.html` by linking to verified local asset `/static/img/engine.jpeg`.
- **Gunicorn WSGI Specification:** Formatted `Procfile` (`web: gunicorn app:app`) and updated `model_info.json` to platform version 2.2.0.

#### Security
- Enabled `SESSION_COOKIE_SECURE` support for production HTTPS deployments.
- Salted password hashing via `werkzeug.security` (PBKDF2/scrypt).
- Clean Git repository established on branch `main` with zero tracked secrets, databases, or private files.

---

## [2.1.0] - 2026-10-18

#### Added
- Repair Cost Estimator engine (`services/repair_estimator.py`) with labor hour benchmarks and city tier pricing.
- Geospatial workshop finder (`services/geospatial_service.py`) integrating OpenStreetMap Overpass and Nominatim APIs.
- Digital Garage maintenance logging and vehicle tracking.
- Three.js 3D chassis and engine visualizer in `static/js/carbot-3d.js`.

---

## [2.0.0] - 2026-10-12

#### Added
- Initial CarBot transformation from client-side prototype to modular Flask application (`app.py`).
- TensorFlow/Keras neural network models for Engine Health diagnostics (`models/engine_health_model.h5`) and conversational NLP (`models/chatbot_model.h5`).
- Heuristic and physics-calibrated fallback inference for environments without GPU/TensorFlow acceleration.
- SQLite database schema initialization with seeded parts and workshop directory.

---

## [1.0.0] - 2025-05-01

#### Initial Prototype
- Conceptual automotive assistant and appointment scheduler.
- Baseline client-side demonstrations and sample automotive datasets.
