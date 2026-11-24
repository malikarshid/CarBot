# Contributing to CarBot

Thank you for your interest in contributing to **CarBot**! This document provides guidelines for code contributions, pull requests, testing standards, and attribution requirements.

---

## 1. Respect for Authorship and Attribution

CarBot was originally conceived, designed, and developed by **Arshid Ahmad Malik**.
- All contributors must preserve original copyright notices, license headers, and attribution in primary documentation (`README.md`, `LICENSE`, and `THIRD_PARTY_NOTICES.md`).
- Contributions must not introduce plagiarized code or remove required third-party notices (OpenStreetMap, Leaflet.js, Three.js).

---

## 2. Code Quality & Standards

### Python (Backend)
- Adhere to **PEP 8** formatting guidelines.
- Target Python 3.10 through 3.14 compatibility.
- Ensure all database queries utilize SQLite parameterized queries (`?` parameter markers) to prevent SQL injection vulnerabilities.
- Enforce strict user session validation and IDOR protection on any endpoints modifying vehicles, orders, or service history records.

### JavaScript (Frontend)
- Write modern, vanilla ES6+ JavaScript without unnecessary external dependencies.
- Handle all asynchronous calls (`fetch`, async/await) with proper `try...catch` error handling and user-facing notifications.
- Maintain responsive layouts across mobile (320px+), tablet (768px+), and desktop (1024px+) viewports.

---

## 3. Testing Requirements

CarBot maintains a comprehensive automated test suite in `tests/test_carbot.py` covering 56 distinct unit and integration test cases.

Before submitting any Pull Request:
1. Ensure the workspace compiles cleanly:
   ```bash
   python -m compileall -q .
   ```
2. Run the complete pytest test suite:
   ```bash
   python -m pytest -v
   ```
3. All 56 tests must pass with 0 failures and 0 errors.
4. If introducing a new feature, route, or database operation, add accompanying automated tests in `tests/test_carbot.py`.

---

## 4. Pull Request Workflow

1. Fork the repository and create your topic branch:
   ```bash
   git checkout -b feature/your-feature-name
   ```
2. Commit your changes with clear, descriptive commit messages:
   ```bash
   git commit -m "feat(estimator): add electric vehicle battery diagnostic benchmarks"
   ```
3. Ensure no unwanted files (`.env`, `*.db`, caches, or videos) are tracked.
4. Push to your fork and submit a Pull Request against the `main` branch.

---

## 5. Security & Responsible Disclosure

If you discover a security vulnerability, please review [SECURITY.md](file:///c:/Project/Carbot_Main/SECURITY.md) and report it privately rather than opening a public issue.
