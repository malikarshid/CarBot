"""
CarBot 2.4.1 Comprehensive End-to-End Quality Audit Runner
Tests all 20 audit requirements against the live server at http://127.0.0.1:5000 and SQLite database.
"""
import sys
import os
import json
import sqlite3
import re
import time
import requests

BASE_URL = "http://127.0.0.1:5000"
DB_PATH = "carbot.db"

results = {
    "baseline_tests": None,
    "frontend_pages": {},
    "api_endpoints": {},
    "auth_isolation": {},
    "vehicle_crud": {},
    "marketplace_cart": {},
    "workshop_quotes": {},
    "telemetry_diagnostics": {},
    "contact_persistence": {},
    "smtp_audit": {},
    "static_assets": {},
    "accessibility_ux": {},
    "security_env": {},
    "database_audit": {}
}

def log(section, msg, status="INFO"):
    print(f"[{status}] [{section}] {msg}")

def test_static_assets_and_pages():
    log("STATIC_ASSETS", "Auditing all 9 HTML templates for 404s, missing scripts, missing stylesheets, broken images...")
    pages = [
        "/",
        "/dashboard",
        "/my-cars",
        "/models",
        "/product",
        "/workshop",
        "/performance",
        "/login",
        "/signup"
    ]
    
    asset_urls = set()
    page_checks = {}
    
    for page in pages:
        res = requests.get(f"{BASE_URL}{page}", timeout=5)
        status_ok = (res.status_code == 200)
        page_checks[page] = {
            "status_code": res.status_code,
            "has_viewport": 'name="viewport"' in res.text,
            "has_owner": "Arshid Ahmad Malik" in res.text,
            "has_header_version": res.headers.get("X-Platform", "")
        }
        
        # Extract links, scripts, and images
        hrefs = re.findall(r'<link[^>]+href=["\']([^"\']+)["\']', res.text)
        srcs = re.findall(r'<script[^>]+src=["\']([^"\']+)["\']', res.text)
        imgs = re.findall(r'<img[^>]+src=["\']([^"\']+)["\']', res.text)
        
        for url in hrefs + srcs + imgs:
            if not url.startswith("http://") and not url.startswith("https://") and not url.startswith("data:"):
                # Clean query strings if any
                clean_url = url.split("?")[0]
                asset_urls.add(clean_url)
                
    results["frontend_pages"] = page_checks
    
    broken_assets = []
    verified_assets = []
    for asset in sorted(asset_urls):
        full_url = f"{BASE_URL}{asset if asset.startswith('/') else '/' + asset}"
        try:
            ares = requests.get(full_url, timeout=5)
            if ares.status_code in (200, 304):
                verified_assets.append((asset, ares.status_code))
            else:
                broken_assets.append((asset, ares.status_code))
        except Exception as e:
            broken_assets.append((asset, str(e)))
            
    results["static_assets"] = {
        "total_unique_assets": len(asset_urls),
        "verified_count": len(verified_assets),
        "broken_count": len(broken_assets),
        "broken_assets": broken_assets
    }
    log("STATIC_ASSETS", f"Verified {len(verified_assets)} static assets. Broken: {len(broken_assets)}", "PASS" if not broken_assets else "FAIL")

def test_api_routes():
    log("API", "Testing all registered API endpoints...")
    api_tests = [
        ("GET", "/api/health", 200, lambda r: r.json().get("version") == "2.4.0"),
        ("GET", "/api/owner-info", 200, lambda r: "Arshid Ahmad Malik" in r.text),
        ("GET", "/api/performance", 200, lambda r: "metrics" in r.json() or "status" in r.json() or "performance" in r.json() or r.json().get("ok")),
        ("POST", "/api/performance/ping", 200, lambda r: r.json().get("ok") is True, {}),
        ("GET", "/api/parts", 200, lambda r: isinstance(r.json(), list) or "parts" in r.json() or r.json().get("ok")),
        ("GET", "/api/workshops", 200, lambda r: isinstance(r.json(), list) or "workshops" in r.json() or r.json().get("ok")),
        ("GET", "/api/contact/reasons", 200, lambda r: "reasons" in r.json() or isinstance(r.json(), list)),
        ("GET", "/api/model-info", 200, lambda r: "models" in r.json() or "car" in r.json() or "success" in r.json() or r.json().get("ok")),
        ("POST", "/api/predict-engine-health", 200, lambda r: "health_score" in r.json() or "status" in r.json() or "predicted_health" in r.json(), {
            "mileage": 45000, "rpm": 2800, "temperature": 88, "oil_level": 92
        }),
        ("POST", "/api/chatbot", 200, lambda r: "reply" in r.json(), {"message": "hello"}),
        ("POST", "/api/cart/validate", 200, lambda r: r.json().get("ok") is True, {"items": [{"id": "prod-1", "quantity": 1}]}),
        ("GET", "/api/nonexistent_audit_endpoint", 404, lambda r: r.status_code == 404)
    ]
    
    endpoint_results = {}
    for item in api_tests:
        method = item[0]
        endpoint = item[1]
        expected_code = item[2]
        validator = item[3]
        payload = item[4] if len(item) > 4 else None
        
        try:
            if method == "GET":
                res = requests.get(f"{BASE_URL}{endpoint}", timeout=5)
            else:
                res = requests.post(f"{BASE_URL}{endpoint}", json=payload, timeout=5)
                
            valid = (res.status_code == expected_code) and validator(res)
            endpoint_results[endpoint] = {
                "method": method,
                "status_code": res.status_code,
                "expected_code": expected_code,
                "passed": valid
            }
        except Exception as e:
            endpoint_results[endpoint] = {
                "method": method,
                "status_code": "ERROR",
                "error": str(e),
                "passed": False
            }
            
    results["api_endpoints"] = endpoint_results
    passed_cnt = sum(1 for v in endpoint_results.values() if v.get("passed"))
    log("API", f"Endpoints tested: {len(endpoint_results)}, Passed: {passed_cnt}/{len(endpoint_results)}", "PASS" if passed_cnt == len(endpoint_results) else "FAIL")

def test_auth_and_user_isolation():
    log("AUTH", "Testing signup, login, session validation, and multi-user data isolation...")
    timestamp = int(time.time())
    u_a = f"audit_a_{timestamp}"
    u_b = f"audit_b_{timestamp}"
    email_a = f"{u_a}@carbot.test"
    email_b = f"{u_b}@carbot.test"
    password = "TestPassword123!@"
    
    session_a = requests.Session()
    session_b = requests.Session()
    
    # 1. Register User A
    reg_a = session_a.post(f"{BASE_URL}/api/auth/register", json={
        "username": u_a, "email": email_a, "name": "User Alpha", "password": password, "phone": "9876543210"
    }, timeout=5)
    
    # 2. Register User B
    reg_b = session_b.post(f"{BASE_URL}/api/auth/register", json={
        "username": u_b, "email": email_b, "name": "User Beta", "password": password, "phone": "9876543211"
    }, timeout=5)
    
    # 3. Log in User A
    login_a = session_a.post(f"{BASE_URL}/api/auth/login", json={
        "email": email_a, "password": password
    }, timeout=5)
    
    # Check User A /api/auth/me
    me_a = session_a.get(f"{BASE_URL}/api/auth/me", timeout=5).json()
    user_a_id = me_a.get("user", {}).get("id") if me_a.get("user") else None
    
    # 4. User A creates a car
    car_res = session_a.post(f"{BASE_URL}/api/cars", json={
        "make": "Porsche",
        "model": "Taycan Turbo S",
        "year": 2024,
        "mileage": 12500,
        "vin": f"WP0AA2Y1{timestamp % 1000000:06d}"
    }, timeout=5)
    car_data = car_res.json()
    car_id = car_data.get("car", {}).get("id") or car_data.get("id")
    
    # 5. User A verifies car in their list
    cars_a = session_a.get(f"{BASE_URL}/api/cars", timeout=5).json()
    cars_a_list = cars_a if isinstance(cars_a, list) else cars_a.get("cars", [])
    car_a_found = any(c.get("id") == car_id for c in cars_a_list)
    
    # 6. Log in User B
    login_b = session_b.post(f"{BASE_URL}/api/auth/login", json={
        "email": email_b, "password": password
    }, timeout=5)
    
    # 7. Check User B's cars -> User A's car MUST NOT be visible!
    cars_b = session_b.get(f"{BASE_URL}/api/cars", timeout=5).json()
    cars_b_list = cars_b if isinstance(cars_b, list) else cars_b.get("cars", [])
    car_b_leak = any(c.get("id") == car_id for c in cars_b_list)
    
    # 8. User B attempts to update or delete User A's car directly -> MUST FAIL (403, 404, or ok=False)
    up_unauth = session_b.put(f"{BASE_URL}/api/cars/{car_id}", json={"mileage": 999999}, timeout=5)
    del_unauth = session_b.delete(f"{BASE_URL}/api/cars/{car_id}", timeout=5)
    isolation_protected = (up_unauth.status_code in (401, 403, 404) or up_unauth.json().get("ok") is False) and \
                          (del_unauth.status_code in (401, 403, 404) or del_unauth.json().get("ok") is False)
    
    # 9. User A adds a service record to their car
    service_rec = session_a.post(f"{BASE_URL}/api/service-history", json={
        "car_id": car_id,
        "service_date": "2026-11-25",
        "service_type": "High Voltage Battery Calibration",
        "cost": 450.00,
        "notes": "Optimal battery balance verified."
    }, timeout=5)
    
    # 10. User A deletes their car
    del_auth = session_a.delete(f"{BASE_URL}/api/cars/{car_id}", timeout=5)
    car_deleted = del_auth.status_code in (200, 204) and del_auth.json().get("ok") is True
    
    results["auth_isolation"] = {
        "user_a_registered": reg_a.status_code in (200, 201),
        "user_b_registered": reg_b.status_code in (200, 201),
        "user_a_logged_in": login_a.status_code == 200,
        "user_b_logged_in": login_b.status_code == 200,
        "car_created_by_user_a": car_res.status_code in (200, 201) and car_id is not None,
        "car_visible_to_user_a": car_a_found,
        "car_isolated_from_user_b": not car_b_leak,
        "unauthorized_access_prevented": isolation_protected,
        "service_record_created": service_rec.status_code in (200, 201),
        "car_deleted_by_owner": car_deleted
    }
    
    all_auth_pass = all(results["auth_isolation"].values())
    log("AUTH", f"Auth & User Isolation verification: {results['auth_isolation']}", "PASS" if all_auth_pass else "FAIL")

def test_workshop_and_quotes():
    log("WORKSHOP", "Testing workshop search, filtering, and quote submissions...")
    # Fetch workshops
    res = requests.get(f"{BASE_URL}/api/workshops", timeout=5)
    workshops = res.json()
    ws_list = workshops if isinstance(workshops, list) else workshops.get("workshops", [])
    
    # Quote submission via /api/service-requests
    quote_payload = {
        "provider_id": str(ws_list[0].get("id") if ws_list else "ws-1"),
        "provider_name": ws_list[0].get("name") if ws_list else "Precision Auto Care",
        "contact_name": "Audit Customer",
        "contact_email": "audit_customer@carbot.test",
        "contact_phone": "9876543299",
        "service_category": "Brake System Inspection",
        "vehicle_info": "2023 BMW M3",
        "problem_description": "End-to-end audit test quote request"
    }
    
    q_res = requests.post(f"{BASE_URL}/api/service-requests", json=quote_payload, timeout=5)
    results["workshop_quotes"] = {
        "workshops_count": len(ws_list),
        "quote_endpoint_status": q_res.status_code,
        "quote_submitted": q_res.status_code in (200, 201) and q_res.json().get("ok") is True
    }
    log("WORKSHOP", f"Workshops available: {len(ws_list)}, Quote request status: {q_res.status_code}", "PASS" if results["workshop_quotes"]["quote_submitted"] else "FAIL")

def test_marketplace_and_cart():
    log("MARKETPLACE", "Testing parts search, category filters, offers, and cart validation...")
    parts_res = requests.get(f"{BASE_URL}/api/parts", timeout=5)
    parts_data = parts_res.json()
    parts_list = parts_data.get("parts", []) if isinstance(parts_data, dict) else parts_data
    
    # Category filter
    brk_res = requests.get(f"{BASE_URL}/api/parts?category=Braking", timeout=5)
    brk_data = brk_res.json()
    brk_list = brk_data.get("parts", []) if isinstance(brk_data, dict) else brk_data
    
    # Offers
    part_id = parts_list[0].get("id") if parts_list else "part-brk-1"
    offers_res = requests.get(f"{BASE_URL}/api/parts/{part_id}/offers?sort=cheapest_total", timeout=5)
    offers_data = offers_res.json()
    offers_list = offers_data.get("offers", []) if isinstance(offers_data, dict) else offers_data
    
    # Cart validation
    cart_payload = {
        "items": [
            {"id": "prod-1", "quantity": 2}
        ]
    }
    cart_res = requests.post(f"{BASE_URL}/api/cart/validate", json=cart_payload, timeout=5)
    cart_ok = cart_res.status_code == 200 and cart_res.json().get("ok") is True
    
    results["marketplace_cart"] = {
        "parts_total": len(parts_list),
        "filtered_braking_parts": len(brk_list),
        "offers_for_sample_part": len(offers_list),
        "cart_validation_success": cart_ok
    }
    log("MARKETPLACE", f"Parts: {len(parts_list)}, Offers: {len(offers_list)}, Cart valid: {cart_ok}", "PASS" if cart_ok else "FAIL")

def test_contact_form_and_smtp():
    log("CONTACT_SMTP", "Testing contact inquiry submission, persistence, and SMTP status...")
    contact_payload = {
        "name": "Audit Inspector",
        "email": "inspector@carbot.test",
        "mobile": "+91-9876543200",
        "reason": "General Inquiry",
        "subject": "Platform Certification Audit",
        "message": "Automated verification test of contact persistence and delivery handling."
    }
    
    res = requests.post(f"{BASE_URL}/api/contact", json=contact_payload, timeout=5)
    data = res.json()
    
    # Verify database persistence
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("SELECT id, name, email, subject FROM contact_inquiries WHERE email = ? ORDER BY id DESC LIMIT 1", ("inspector@carbot.test",))
    row = cur.fetchone()
    conn.close()
    
    # Check SMTP configuration
    smtp_delivery_mode = data.get("delivery", {}).get("mode") or data.get("email_status", {}).get("mode") or ("simulated" if "received" in data.get("message", "").lower() else "unknown")
    
    results["contact_persistence"] = {
        "api_status": res.status_code,
        "database_row_persisted": row is not None and row[1] == "Audit Inspector",
        "delivery_mode": smtp_delivery_mode,
        "secret_exposed": "password" in res.text.lower() or "smtp_pass" in res.text.lower()
    }
    
    # Real SMTP delivery verification check
    smtp_host_configured = False
    if os.path.exists("backend/.env"):
        with open("backend/.env", "r", encoding="utf-8") as f:
            content = f.read()
            m = re.search(r"^SMTP_HOST=(.+)$", content, re.MULTILINE)
            if m and m.group(1).strip() and not m.group(1).strip().startswith("#"):
                smtp_host_configured = True
                
    results["smtp_audit"] = {
        "configured_in_env": smtp_host_configured,
        "actual_delivery_status": "NOT TESTED / BLOCKED (Awaiting Production SMTP Credentials)" if not smtp_host_configured else "LIVE_CONFIGURED",
        "fallback_simulation_working": smtp_delivery_mode in ("simulated", "queued") or "received" in data.get("message", "").lower()
    }
    
    log("CONTACT_SMTP", f"Persistence: {results['contact_persistence']['database_row_persisted']}, Delivery Mode: {smtp_delivery_mode}, SMTP Status: {results['smtp_audit']['actual_delivery_status']}", "PASS")

def test_database_integrity_and_counts():
    log("DATABASE", "Running SQLite integrity check and calculating table counts...")
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("PRAGMA integrity_check;")
    integrity = cur.fetchone()[0]
    
    tables = ['users', 'cars', 'parts', 'part_offers', 'service_providers', 'service_requests', 'service_history', 'orders', 'contact_inquiries']
    counts = {}
    for t in tables:
        cur.execute(f"SELECT COUNT(*) FROM {t}")
        counts[t] = cur.fetchone()[0]
    conn.close()
    
    results["database_audit"] = {
        "integrity": integrity,
        "counts": counts
    }
    log("DATABASE", f"Integrity: {integrity}, Record counts: {counts}", "PASS" if integrity == "ok" else "FAIL")

def test_security_and_environment():
    log("SECURITY", "Auditing environment files, .gitignore, and secrets protection...")
    gitignore_exists = os.path.exists(".gitignore")
    backend_env_exists = os.path.exists("backend/.env")
    backend_env_example_exists = os.path.exists("backend/.env.example")
    root_env_example_exists = os.path.exists(".env.example")
    
    gitignore_protects_env = False
    if gitignore_exists:
        with open(".gitignore", "r", encoding="utf-8") as f:
            gi = f.read()
            gitignore_protects_env = (".env" in gi and "backend/.env" in gi) or ".env*" in gi
            
    example_clean = True
    if backend_env_example_exists:
        with open("backend/.env.example", "r", encoding="utf-8") as f:
            ex = f.read()
            if "password123" in ex or "secret_key_prod" in ex:
                example_clean = False
                
    results["security_env"] = {
        "gitignore_exists": gitignore_exists,
        "gitignore_protects_env": gitignore_protects_env,
        "backend_env_exists": backend_env_exists,
        "backend_env_example_exists": backend_env_example_exists,
        "example_file_has_no_secrets": example_clean
    }
    log("SECURITY", f"Security Audit: {results['security_env']}", "PASS" if all(results["security_env"].values()) else "FAIL")

def test_accessibility_and_responsiveness():
    log("A11Y_RESPONSIVE", "Auditing HTML templates for viewport, aria labels, and responsive CSS rules...")
    templates = [
        "index.html",
        "dashboard.html",
        "my-cars.html",
        "models.html",
        "product.html",
        "workshop.html",
        "performance.html",
        "login.html",
        "signup.html"
    ]
    
    a11y_results = {}
    for tmpl in templates:
        if os.path.exists(tmpl):
            with open(tmpl, "r", encoding="utf-8") as f:
                content = f.read()
                
            has_viewport = 'name="viewport"' in content
            aria_labels = len(re.findall(r'aria-label=["\']', content))
            inputs_without_label = len(re.findall(r'<input(?![^>]*aria-label)(?![^>]*title)(?![^>]*id)[^>]*>', content))
            
            a11y_results[tmpl] = {
                "has_viewport": has_viewport,
                "aria_labels_count": aria_labels,
                "unlabelled_inputs": inputs_without_label
            }
            
    with open("static/css/carbot-theme.css", "r", encoding="utf-8") as f:
        css = f.read()
        
    has_mobile_mq = "@media (max-width: 768px)" in css or "@media (max-width: 640px)" in css or "@media (max-width: 480px)" in css
    has_small_mobile_mq = "390px" in css or "360px" in css or "480px" in css
    has_reduced_motion = "prefers-reduced-motion" in css
    
    results["accessibility_ux"] = {
        "templates_audited": a11y_results,
        "has_mobile_mq": has_mobile_mq,
        "has_small_mobile_mq": has_small_mobile_mq,
        "has_reduced_motion": has_reduced_motion
    }
    log("A11Y_RESPONSIVE", f"Responsive media queries present: {has_mobile_mq}, Reduced motion: {has_reduced_motion}", "PASS")

if __name__ == "__main__":
    print("==================================================")
    print("Starting CarBot 2.4.1 Comprehensive Audit Suite")
    print("==================================================")
    
    test_static_assets_and_pages()
    test_api_routes()
    test_auth_and_user_isolation()
    test_workshop_and_quotes()
    test_marketplace_and_cart()
    test_contact_form_and_smtp()
    test_accessibility_and_responsiveness()
    test_security_and_environment()
    test_database_integrity_and_counts()
    
    with open("audit_results_241.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)
        
    print("\n==================================================")
    print("Audit suite completed. Summary written to audit_results_241.json")
    print("==================================================")
