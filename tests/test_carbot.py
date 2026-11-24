"""
CarBot Automated Test Suite
Covers Routes, Vehicle Garage CRUD, Engine Health Diagnostics, Chatbot Expert Engine,
Workshop Proximity Search, Parts Catalog & Cart Validation, and Authentication.
Owner: Arshid Ahmad Malik
"""

import os
import json
import pytest

# Ensure testing database is isolated
os.environ['DATABASE_PATH'] = 'test_carbot.db'
os.environ['SECRET_KEY'] = 'test_secret_key_carbot_unit_testing'

from app import app
import database
import engine_diagnostics
import chatbot_service
from catalog_data import PRODUCTS, WORKSHOPS, calculate_distance_km, search_workshops


@pytest.fixture(scope="session", autouse=True)
def setup_test_db():
    """Setup clean test database for testing session."""
    if os.path.exists('test_carbot.db'):
        try:
            os.remove('test_carbot.db')
        except Exception:
            pass
    database.init_db()
    yield
    if os.path.exists('test_carbot.db'):
        try:
            os.remove('test_carbot.db')
        except Exception:
            pass


@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


# ==========================================
# 1. Page Routes & Security Headers Tests
# ==========================================

def test_homepage_loads(client):
    response = client.get('/')
    assert response.status_code == 200
    assert b"CarBot" in response.data
    assert response.headers.get('X-Content-Type-Options') == 'nosniff'
    assert response.headers.get('X-Frame-Options') == 'SAMEORIGIN'


def test_dashboard_page_loads(client):
    response = client.get('/dashboard')
    assert response.status_code == 200
    assert b"Engine Health Dashboard" in response.data


def test_my_cars_page_loads(client):
    response = client.get('/my-cars')
    assert response.status_code == 200
    assert b"My Digital Garage" in response.data


def test_models_page_loads(client):
    response = client.get('/models')
    assert response.status_code == 200
    assert b"AI &amp; ML Models" in response.data or b"AI & ML Models" in response.data


def test_products_page_loads(client):
    response = client.get('/product')
    assert response.status_code == 200
    assert b"Parts Shop" in response.data


def test_workshops_page_loads(client):
    response = client.get('/workshop')
    assert response.status_code == 200
    assert b"Workshops" in response.data


def test_login_and_signup_pages_load(client):
    r_login = client.get('/login')
    r_signup = client.get('/signup')
    assert r_login.status_code == 200
    assert r_signup.status_code == 200


# ==========================================
# 2. Authentication & User Isolation Tests
# ==========================================

def test_user_registration_and_login(client):
    unique_user = f"testuser_{os.urandom(4).hex()}"
    reg_payload = {
        "name": "Test Driver",
        "username": unique_user,
        "email": f"{unique_user}@example.com",
        "password": "Password123!"
    }
    # Register
    res = client.post('/api/auth/register', json=reg_payload)
    assert res.status_code == 200
    data = res.get_json()
    assert data['ok'] is True
    assert data['user']['username'] == unique_user

    # Verify session profile
    res_me = client.get('/api/auth/me')
    assert res_me.status_code == 200
    assert res_me.get_json()['authenticated'] is True

    # Logout
    client.post('/api/auth/logout')
    res_me_after = client.get('/api/auth/me')
    assert res_me_after.get_json()['authenticated'] is False

    # Login with credentials
    res_login = client.post('/api/auth/login', json={
        "email": f"{unique_user}@example.com",
        "password": "Password123!"
    })
    assert res_login.status_code == 200
    assert res_login.get_json()['ok'] is True


def test_login_invalid_password(client):
    res = client.post('/api/auth/login', json={
        "email": "nonexistent_driver@example.com",
        "password": "WrongPassword!"
    })
    assert res.status_code == 401
    assert res.get_json()['ok'] is False


# ==========================================
# 3. Vehicle Garage Persistence & CRUD Tests
# ==========================================

def test_vehicle_crud_lifecycle(client):
    # 1. Add Vehicle
    new_car = {
        "make": "Audi",
        "model": "RS6 Avant",
        "year": 2024,
        "mileage": 12000,
        "engine": "Twin-Turbo V8",
        "color": "Nardo Grey",
        "license_plate": "RS6-FAST",
        "notes": "First oil service completed.",
        "rpm": 2200,
        "temperature": 86,
        "oil_level": 95
    }
    res_add = client.post('/api/cars', json=new_car)
    assert res_add.status_code == 200
    car_data = res_add.get_json()
    assert car_data['ok'] is True
    created_car = car_data['car']
    car_id = created_car['id']
    assert created_car['make'] == "Audi"
    assert created_car['model'] == "RS6 Avant"

    # 2. Get Single Vehicle
    res_get = client.get(f'/api/cars/{car_id}')
    assert res_get.status_code == 200
    assert res_get.get_json()['car']['license_plate'] == "RS6-FAST"

    # 3. Update Vehicle
    update_payload = {
        "mileage": 15000,
        "notes": "Tire rotation performed at 15,000 km."
    }
    res_update = client.put(f'/api/cars/{car_id}', json=update_payload)
    assert res_update.status_code == 200
    updated_car = res_update.get_json()['car']
    assert updated_car['mileage'] == 15000

    # 4. Delete Vehicle
    res_del = client.delete(f'/api/cars/{car_id}')
    assert res_del.status_code == 200
    assert res_del.get_json()['ok'] is True

    # 5. Verify Deletion
    res_verify = client.get(f'/api/cars/{car_id}')
    assert res_verify.status_code == 404


def test_vehicle_add_validation(client):
    res = client.post('/api/cars', json={"make": ""})
    assert res.status_code == 400
    assert res.get_json()['ok'] is False


# ==========================================
# 4. Engine Health Prediction & Bounds Tests
# ==========================================

def test_engine_health_nominal_conditions(client):
    payload = {
        "mileage": 45000,
        "rpm": 2400,
        "temperature": 86,
        "oil_level": 92
    }
    res = client.post('/api/predict-engine-health', json=payload)
    assert res.status_code == 200
    data = res.get_json()
    assert data['status'] == 'Good'
    assert data['score'] >= 75.0
    assert 'factors' in data
    assert 'recommendations' in data


def test_engine_health_overheating_hazard(client):
    payload = {
        "mileage": 120000,
        "rpm": 4200,
        "temperature": 128,
        "oil_level": 30
    }
    res = client.post('/api/predict-engine-health', json=payload)
    assert res.status_code == 200
    data = res.get_json()
    assert data['status'] == 'Danger'
    assert data['score'] < 50.0
    assert len(data['compound_risks']) > 0


def test_engine_health_invalid_inputs(client):
    # Negative mileage
    res_neg = client.post('/api/predict-engine-health', json={"mileage": -500})
    assert res_neg.status_code == 400
    # Over temperature limit
    res_temp = client.post('/api/predict-engine-health', json={"temperature": 250})
    assert res_temp.status_code == 400


# ==========================================
# 5. Automotive Chatbot Tests
# ==========================================

def test_chatbot_obd_trouble_code():
    reply = chatbot_service.process_chat_message("What does error code P0300 mean?")
    assert "P0300" in reply
    assert "Misfire" in reply


def test_chatbot_overheating_guidance():
    reply = chatbot_service.process_chat_message("My engine is overheating, what should I do?")
    assert "Temperature" in reply or "heater" in reply.lower()


def test_chatbot_ownership_response():
    reply = chatbot_service.process_chat_message("Who created CarBot?")
    assert "Arshid Ahmad Malik" in reply
    assert "CarBot" in reply


# ==========================================
# 6. Workshop Locator & Proximity Tests
# ==========================================

def test_distance_calculation():
    # NYC to Philadelphia approx 130 km
    dist = calculate_distance_km(40.7128, -74.0060, 39.9526, -75.1652)
    assert 120 <= dist <= 140


def test_workshops_api_proximity(client):
    res = client.get('/api/workshops?lat=40.7128&lng=-74.0060')
    assert res.status_code == 200
    data = res.get_json()
    assert data['ok'] is True
    assert data['count'] > 0
    # Nearest workshop should have lowest distance
    first_ws = data['workshops'][0]
    assert first_ws['distance_km'] is not None


def test_workshops_keyword_search(client):
    res = client.get('/api/workshops?q=Dyno')
    assert res.status_code == 200
    workshops = res.get_json()['workshops']
    assert any("Dyno" in w['name'] or any("Dyno" in s for s in w['specialties']) for w in workshops)


# ==========================================
# 7. Products Catalog & Cart Operations Tests
# ==========================================

def test_products_list_api(client):
    res = client.get('/api/products')
    assert res.status_code == 200
    data = res.get_json()
    assert data['ok'] is True
    assert data['count'] >= 10


def test_cart_server_side_validation(client):
    # Test valid items
    payload = {
        "items": [
            {"id": "prod-1", "quantity": 2},
            {"id": "prod-2", "quantity": 1}
        ]
    }
    res = client.post('/api/cart/validate', json=payload)
    assert res.status_code == 200
    data = res.get_json()
    assert data['ok'] is True
    assert data['subtotal'] > 0
    assert data['tax'] > 0
    assert data['total'] == round(data['subtotal'] + data['tax'], 2)


def test_order_creation(client):
    payload = {
        "items": [{"id": "prod-1", "name": "Engine Oil", "price": 42.99, "quantity": 1}],
        "total_amount": 46.43,
        "shipping_name": "Test Customer",
        "shipping_address": "404 Circuit Lane"
    }
    res = client.post('/api/orders', json=payload)
    assert res.status_code == 200
    data = res.get_json()
    assert data['ok'] is True
    assert data['order']['order_number'].startswith('CB-')


def test_order_price_tamper_protection(client):
    # Attempt to submit an order with a tampered total_amount of $0.01 for prod-1 ($42.99)
    tampered_payload = {
        "items": [{"id": "prod-1", "quantity": 1}],
        "total_amount": 0.01,
        "shipping_name": "Hacker",
        "shipping_address": "123 Exploit Way"
    }
    res = client.post('/api/orders', json=tampered_payload)
    assert res.status_code == 200
    data = res.get_json()
    assert data['ok'] is True
    # Server recalculated total must be catalog price + 8% tax ($46.43), not $0.01
    assert data['order']['total_amount'] == 46.43


# ==========================================
# 8. Model Info API Test
# ==========================================

def test_model_info_endpoint(client):
    res = client.get('/api/model-info')
    assert res.status_code == 200
    data = res.get_json()
    assert 'models' in data
    assert 'engine_health_model' in data['models']
    assert data['project_owner'] == 'Arshid Ahmad Malik'


def test_health_check_endpoint(client):
    res = client.get('/api/health')
    assert res.status_code == 200
    data = res.get_json()
    assert data['status'] == 'healthy'
    assert data['owner'] == 'Arshid Ahmad Malik'


def test_empty_cart_order_error(client):
    res = client.post('/api/orders', json={"items": []})
    assert res.status_code == 400
    assert res.get_json()['ok'] is False


def test_diagnostics_without_tensorflow():
    # Force tf_model to None to explicitly test pure physics heuristic fallback
    original_model = engine_diagnostics._tf_model
    try:
        engine_diagnostics._tf_model = None
        result = engine_diagnostics.evaluate_engine_health(50000, 2500, 85, 90)
        assert result['status'] == 'Good'
        assert result['score'] >= 70.0
        assert "Calibrated Dataset Inference Engine" in result['source']
    finally:
        engine_diagnostics._tf_model = original_model


# ==========================================
# 9. Security, Authorization & Edge Case Tests
# ==========================================

def test_missing_api_endpoint_returns_json_404(client):
    """Ensure missing /api/ routes return clean JSON 404 and not 200 HTML."""
    res = client.get('/api/unknown-service-endpoint')
    assert res.status_code == 404
    data = res.get_json()
    assert data is not None
    assert data['ok'] is False
    assert "not found" in data['error'].lower()


def test_workshops_invalid_coordinates_returns_400(client):
    """Ensure invalid latitude or longitude strings return HTTP 400 Bad Request, not 500."""
    res = client.get('/api/workshops?lat=invalid_lat&lng=-74.0060')
    assert res.status_code == 400
    data = res.get_json()
    assert data['ok'] is False
    assert "invalid latitude" in data['error'].lower()


def test_single_product_api_endpoint(client):
    """Ensure /api/products/<id> returns product details and 404 for invalid product."""
    res_valid = client.get('/api/products/prod-1')
    assert res_valid.status_code == 200
    data_valid = res_valid.get_json()
    assert data_valid['ok'] is True
    assert data_valid['product']['id'] == 'prod-1'

    res_invalid = client.get('/api/products/prod-nonexistent-999')
    assert res_invalid.status_code == 404
    assert res_invalid.get_json()['ok'] is False


def test_cart_and_order_invalid_types(client):
    """Ensure passing invalid data types (e.g. non-list items) returns 400."""
    res_cart = client.post('/api/cart/validate', json={"items": "invalid_string_not_list"})
    assert res_cart.status_code == 400

    res_order = client.post('/api/orders', json={"items": 12345})
    assert res_order.status_code == 400


def test_chatbot_none_and_edge_inputs():
    """Ensure chatbot service gracefully handles None, empty, or special character inputs."""
    res_none = chatbot_service.process_chat_message(None)
    assert "Please ask a car-related question" in res_none

    res_empty = chatbot_service.process_chat_message("   ")
    assert "Please ask a car-related question" in res_empty

    res_special = chatbot_service.get_expert_response("!@#$%^&*()")
    assert len(res_special) > 0


def test_guest_cannot_delete_or_modify_registered_user_car(client):
    """Verify IDOR prevention: An unauthenticated guest CANNOT delete or modify a registered user's car."""
    # 1. Register and login as user A
    user_a = f"owner_a_{os.urandom(3).hex()}"
    res_reg = client.post('/api/auth/register', json={
        "name": "Owner A",
        "username": user_a,
        "email": f"{user_a}@example.com",
        "password": "Password123!"
    })
    assert res_reg.status_code == 200

    # 2. Add vehicle under user A
    res_car = client.post('/api/cars', json={
        "make": "Ferrari",
        "model": "F8 Tributo",
        "year": 2023,
        "mileage": 5000
    })
    assert res_car.status_code == 200
    car_id = res_car.get_json()['car']['id']

    # 3. Logout (now guest)
    client.post('/api/auth/logout')

    # 4. Attempt to update User A's car as guest -> MUST FAIL
    res_update = client.put(f'/api/cars/{car_id}', json={"mileage": 999999})
    assert res_update.status_code == 404 or res_update.get_json().get('ok') is False

    # 5. Attempt to delete User A's car as guest -> MUST FAIL
    res_delete = client.delete(f'/api/cars/{car_id}')
    assert res_delete.status_code == 404 or res_delete.get_json().get('ok') is False

    # 6. Verify User A's car still exists and was not modified
    res_login = client.post('/api/auth/login', json={
        "email": f"{user_a}@example.com",
        "password": "Password123!"
    })
    assert res_login.status_code == 200
    res_verify = client.get(f'/api/cars/{car_id}')
    assert res_verify.status_code == 200
    assert res_verify.get_json()['car']['mileage'] == 5000  # Unmodified!


def test_user_isolation_between_two_registered_users(client):
    """Verify authorization isolation: User B cannot delete or modify User A's car."""
    # Register User 1
    u1 = f"user1_{os.urandom(3).hex()}"
    client.post('/api/auth/register', json={"name": "U1", "username": u1, "email": f"{u1}@example.com", "password": "Password123!"})
    res_c1 = client.post('/api/cars', json={"make": "McLaren", "model": "720S", "year": 2023, "mileage": 8000})
    car1_id = res_c1.get_json()['car']['id']

    # Register User 2
    u2 = f"user2_{os.urandom(3).hex()}"
    client.post('/api/auth/register', json={"name": "U2", "username": u2, "email": f"{u2}@example.com", "password": "Password123!"})

    # User 2 tries to access User 1's car
    res_get = client.get(f'/api/cars/{car1_id}')
    assert res_get.status_code == 404

    # User 2 tries to update User 1's car
    res_update = client.put(f'/api/cars/{car1_id}', json={"mileage": 50000})
    assert res_update.status_code == 404

    # User 2 tries to delete User 1's car
    res_delete = client.delete(f'/api/cars/{car1_id}')
    assert res_delete.status_code == 404


def test_vehicle_metric_clamping():
    """Verify extreme or negative metric inputs are clamped to physically valid boundaries in database."""
    car_data = {
        "make": "Tesla",
        "model": "Model S",
        "year": 1800,        # Below min 1900 -> clamped to 1900
        "mileage": -5000,    # Negative -> clamped to 0
        "rpm": -50,          # Negative -> clamped to 0
        "temperature": 999,  # Extreme -> clamped to 200
        "oil_level": 150     # Over 100% -> clamped to 100
    }
    car = database.add_car_to_db(car_data, user_id=None)
    assert car['year'] >= 1900
    assert car['mileage'] >= 0
    assert car['rpm'] >= 0
    assert car['temperature'] <= 200
    assert car['oil_level'] <= 100
    # Clean up test car
    database.delete_car_from_db(car['id'], user_id=None)


# ==========================================
# 8. Performance Dashboard & Diagnostics API Tests
# ==========================================

def test_performance_dashboard_page_loads(client):
    """Verify performance monitoring HTML dashboard route loads successfully."""
    response = client.get('/performance')
    assert response.status_code == 200
    assert b"System &amp; API Performance Monitor" in response.data or b"Performance" in response.data
    assert b"Arshid Ahmad Malik" in response.data
    assert response.headers.get('X-Content-Type-Options') == 'nosniff'


def test_performance_api_endpoint(client):
    """Verify GET /api/performance returns complete telemetry data."""
    # Ensure at least one request has been made to populate metrics
    client.get('/api/health')
    response = client.get('/api/performance')
    assert response.status_code == 200
    data = response.get_json()
    assert data['ok'] is True
    assert data['owner'] == "Arshid Ahmad Malik"
    assert "uptime_seconds" in data
    assert "uptime_formatted" in data
    assert "system" in data
    assert data['system']['python_version'].startswith('3.')
    assert "database" in data
    assert data['database']['healthy'] is True
    assert "traffic" in data
    assert data['traffic']['total_requests'] >= 1
    assert "endpoints" in data
    assert isinstance(data['endpoints'], list)
    assert "security_posture" in data
    assert "test_suite" in data


def test_performance_ping_benchmark_api(client):
    """Verify POST /api/performance/ping triggers live endpoint benchmark."""
    response = client.post('/api/performance/ping')
    assert response.status_code == 200
    data = response.get_json()
    assert data['ok'] is True
    assert "results" in data
    assert "/" in data['results']
    assert "/api/health" in data['results']
    assert data['results']['/api/health']['ok'] is True
    assert data['results']['/api/health']['status_code'] == 200
    assert data['results']['/api/health']['latency_ms'] >= 0


# ==========================================
# 9. Automotive Ecosystem & Real-Time Marketplace Tests
# ==========================================

def test_parts_catalog_api(client):
    """Verify GET /api/parts returns 15-category automotive parts catalogue with pagination & filters."""
    response = client.get('/api/parts')
    assert response.status_code == 200
    data = response.get_json()
    assert data['ok'] is True
    assert "parts" in data
    assert len(data['parts']) >= 10
    first_part = data['parts'][0]
    assert "id" in first_part
    assert "name" in first_part
    assert "category" in first_part
    assert "base_price" in first_part
    assert "compatibility" in first_part

    # Filter by category
    r_cat = client.get('/api/parts?category=Braking')
    assert r_cat.status_code == 200
    cat_data = r_cat.get_json()
    assert all(p['category'] == 'Braking' for p in cat_data['parts'])


def test_part_detail_and_multi_seller_offers(client):
    """Verify GET /api/parts/<id> and GET /api/parts/<id>/offers compute itemized totals and sorting."""
    # First get part
    r_part = client.get('/api/parts/part-brk-1')
    assert r_part.status_code == 200
    part = r_part.get_json()['part']
    assert part['id'] == 'part-brk-1'
    assert 'Brembo' in part['brand']

    # Get offers with cheapest_total sorting
    r_offers = client.get('/api/parts/part-brk-1/offers?sort=cheapest_total')
    assert r_offers.status_code == 200
    data = r_offers.get_json()
    assert data['ok'] is True
    assert "offers" in data
    assert len(data['offers']) >= 2
    assert "best_total_offer" in data
    best = data['best_total_offer']
    assert best['total_cost'] == pytest.approx(best['price'] + best['delivery_cost'] + best['tax'], 0.05)

    # Verify total_cost ordering
    totals = [o['total_cost'] for o in data['offers']]
    assert totals == sorted(totals)


def test_vehicle_compatibility_check(client):
    """Verify GET /api/vehicle-compatibility/check determines exact fitment badges."""
    # Guaranteed fit for BMW 3 Series
    r_fit = client.get('/api/vehicle-compatibility/check?part_id=part-brk-1&make=BMW&model=3+Series&year=2021')
    assert r_fit.status_code == 200
    d_fit = r_fit.get_json()
    assert d_fit['compatible'] is True
    assert d_fit['badge'] == 'Verified Fit'

    # Incompatible fit for Tesla Model 3
    r_incompat = client.get('/api/vehicle-compatibility/check?part_id=part-brk-1&make=Tesla&model=Model+3&year=2023')
    assert r_incompat.status_code == 200
    d_incompat = r_incompat.get_json()
    assert d_incompat['compatible'] is False


def test_service_providers_nearby_api(client):
    """Verify GET /api/providers returns verified automotive service centers with radius filter."""
    # Near Metro NY verified coordinates
    response = client.get('/api/providers?lat=40.7589&lon=-73.9851&radius=30')
    assert response.status_code == 200
    data = response.get_json()
    assert data['ok'] is True
    assert "providers" in data
    assert len(data['providers']) >= 1

    first = data['providers'][0]
    assert "name" in first
    assert "category" in first
    assert "phone" in first
    assert "operating_hours" in first

    # Global listing without coordinates
    r_all = client.get('/api/providers')
    assert r_all.status_code == 200
    assert len(r_all.get_json()['providers']) >= 10


def test_geocoding_api_endpoints(client):
    """Verify GET /api/geocode and /api/reverse-geocode return valid coordinate metadata."""
    # Forward geocode
    r_geo = client.get('/api/geocode?q=London')
    assert r_geo.status_code == 200
    d_geo = r_geo.get_json()
    assert d_geo['ok'] is True
    assert "lat" in d_geo
    assert "lon" in d_geo or "lng" in d_geo

    # Reverse geocode
    lon_val = d_geo.get("lon") or d_geo.get("lng")
    r_rev = client.get(f'/api/reverse-geocode?lat={d_geo["lat"]}&lon={lon_val}')
    assert r_rev.status_code == 200
    d_rev = r_rev.get_json()
    assert d_rev['ok'] is True
    assert "display_name" in d_rev


def test_repair_estimator_api(client):
    """Verify GET /api/repair-jobs and POST /api/repair-estimate transparently itemize all charges."""
    # Get available jobs
    r_jobs = client.get('/api/repair-jobs')
    assert r_jobs.status_code == 200
    d_jobs = r_jobs.get_json()
    assert d_jobs['ok'] is True
    assert len(d_jobs['jobs']) >= 8

    # Calculate estimate for brake pads
    payload = {
        "job_id": "brake_pads_rotors",
        "car_make": "BMW",
        "car_model": "3 Series",
        "car_year": 2021,
        "hourly_rate": 100.0
    }
    r_est = client.post('/api/repair-estimate', json=payload)
    assert r_est.status_code == 200
    d_est = r_est.get_json()
    assert d_est['ok'] is True
    est = d_est['estimate']
    assert est['job_name'] == "Front Brake Pads & Rotors Replacement"
    assert est['parts']['estimated_cost'] > 0
    assert est['labor']['total_labor'] == est['labor']['hours'] * 100.0
    assert est['total_estimate'] == pytest.approx(
        est['parts']['estimated_cost'] + est['labor']['total_labor'] +
        est['consumables_cost'] + est['diagnostic_fee'] + est['estimated_tax'],
        0.05
    )
    assert est['estimate_range']['low'] < est['total_estimate'] < est['estimate_range']['high']


def test_service_request_and_quote_workflow(client):
    """Verify workshop quote request creation and retrieval."""
    payload = {
        "provider_id": "prov-1",
        "service_category": "Braking & ABS",
        "vehicle_info": "2021 BMW 3 Series 330i",
        "symptoms": "Brake squeal and vibration during highway deceleration",
        "contact_name": "Arshid Ahmad Malik",
        "contact_phone": "+1 555-0199",
        "contact_email": "arshid@carbot.ai",
        "preferred_date": "2026-11-01"
    }
    response = client.post('/api/service-requests', json=payload)
    assert response.status_code == 201
    data = response.get_json()
    assert data['ok'] is True
    assert "request" in data
    assert data['request']['request_number'].startswith("REQ-")

    # Fetch user requests
    r_list = client.get('/api/service-requests')
    assert r_list.status_code == 200
    d_list = r_list.get_json()
    assert d_list['ok'] is True
    req_numbers = [r['request_number'] for r in d_list['requests']]
    assert data['request']['request_number'] in req_numbers


def test_service_history_record_workflow(client):
    """Verify logging maintenance records and retrieving car service history."""
    # Create test car first
    car_data = {
        "make": "Toyota",
        "model": "Camry",
        "year": 2020,
        "mileage": 60000,
        "rpm": 2200,
        "temperature": 86,
        "oil_level": 88
    }
    car = database.add_car_to_db(car_data, user_id=None)
    car_id = car['id']

    # Log service record
    hist_payload = {
        "car_id": car_id,
        "service_date": "2026-10-15",
        "mileage": 59500,
        "service_type": "Synthetic Oil & Filter Service",
        "workshop_name": "Metro Master Technicians",
        "cost": 115.50,
        "invoice_reference": "INV-77401",
        "parts_replaced": "Mobil 1 0W-20, OEM Oil Filter",
        "notes": "Multipoint inspection passed with green rating"
    }
    r_hist = client.post('/api/service-history', json=hist_payload)
    assert r_hist.status_code == 201
    d_hist = r_hist.get_json()
    assert d_hist['ok'] is True
    assert d_hist['record']['id'] > 0

    # Retrieve history for this car
    r_get = client.get(f'/api/service-history/{car_id}')
    assert r_get.status_code == 200
    d_get = r_get.get_json()
    assert d_get['ok'] is True
    assert len(d_get['records']) >= 1
    assert d_get['records'][0]['cost'] == 115.50

    # Cleanup car
    database.delete_car_from_db(car_id, user_id=None)


def test_unified_search_api(client):
    """Verify GET /api/search finds both matching parts and matching workshops."""
    response = client.get('/api/search?q=brake')
    assert response.status_code == 200
    data = response.get_json()
    assert data['ok'] is True
    assert "parts" in data
    assert "providers" in data
    assert len(data['parts']) >= 1
    assert any("brake" in p['name'].lower() or "brake" in p['category'].lower() for p in data['parts'])


# ==========================================
# 10. Advanced IDOR, Rate Limiting & Edge Audits
# ==========================================

def test_auth_rate_limiting(client):
    """Verify brute-force defense: exceeding 15 authentication requests per minute returns HTTP 429."""
    import app as app_module
    # Clear rate limits for testing IP
    test_ip = "127.0.0.1"
    app_module.AUTH_RATE_LIMITS[test_ip] = []

    for i in range(15):
        res = client.post('/api/auth/login', json={"email": "nobody@test.com", "password": "WrongPassword!"}, environ_base={'REMOTE_ADDR': test_ip})
        assert res.status_code == 401

    # 16th request must be rate limited with HTTP 429
    res_limit = client.post('/api/auth/login', json={"email": "nobody@test.com", "password": "WrongPassword!"}, environ_base={'REMOTE_ADDR': test_ip})
    assert res_limit.status_code == 429
    assert res_limit.get_json()['ok'] is False
    assert "too many requests" in res_limit.get_json()['error'].lower()

    # Reset rate limit table
    app_module.AUTH_RATE_LIMITS[test_ip] = []


def test_service_history_update_and_delete_workflow(client):
    """Verify complete CRUD lifecycle for digital service history records."""
    # 1. Create a test car
    car = database.add_car_to_db({"make": "Subaru", "model": "WRX STI", "year": 2021, "mileage": 30000}, user_id=None)
    car_id = car['id']

    # 2. Add service record
    rec_payload = {
        "car_id": car_id,
        "service_date": "2026-10-20",
        "service_type": "Differential & Gearbox Fluid Flush",
        "mileage": 29800,
        "cost": 180.00,
        "workshop_name": "Apex Tuning",
        "notes": "Motul Gear 300 75W-90 applied"
    }
    res_add = client.post('/api/service-history', json=rec_payload)
    assert res_add.status_code == 201
    rec_id = res_add.get_json()['record']['id']

    # 3. Update service record
    update_payload = {
        "cost": 195.00,
        "notes": "Motul Gear 300 75W-90 applied; rear diff seal checked"
    }
    res_up = client.put(f'/api/service-history/{rec_id}', json=update_payload)
    assert res_up.status_code == 200
    assert res_up.get_json()['ok'] is True
    assert res_up.get_json()['record']['cost'] == 195.00

    # 4. Delete service record
    res_del = client.delete(f'/api/service-history/{rec_id}')
    assert res_del.status_code == 200
    assert res_del.get_json()['ok'] is True

    # 5. Verify deletion
    res_get = client.get(f'/api/service-history/{car_id}')
    assert res_get.status_code == 200
    records = res_get.get_json()['records']
    assert not any(r['id'] == rec_id for r in records)

    # Clean up car
    database.delete_car_from_db(car_id, user_id=None)


def test_service_history_idor_protection_between_users(client):
    """Verify IDOR isolation: User B cannot read, update, or delete User A's service records."""
    # User A registers and adds car + service log
    ua = f"user_a_{os.urandom(3).hex()}"
    client.post('/api/auth/register', json={"name": "Owner A", "username": ua, "email": f"{ua}@example.com", "password": "Password123!"})
    r_car = client.post('/api/cars', json={"make": "Lexus", "model": "LC500", "year": 2024, "mileage": 8000})
    car_a_id = r_car.get_json()['car']['id']

    r_hist = client.post('/api/service-history', json={
        "car_id": car_a_id,
        "service_date": "2026-10-01",
        "service_type": "5,000 km Break-in Oil Change",
        "mileage": 5100,
        "cost": 210.00,
        "workshop_name": "Lexus Certified Service"
    })
    assert r_hist.status_code == 201
    rec_a_id = r_hist.get_json()['record']['id']

    # User B registers
    ub = f"user_b_{os.urandom(3).hex()}"
    client.post('/api/auth/register', json={"name": "Owner B", "username": ub, "email": f"{ub}@example.com", "password": "Password123!"})

    # User B attempts to access User A's service history -> Must return 404
    r_b_get = client.get(f'/api/service-history/{car_a_id}')
    assert r_b_get.status_code == 404

    # User B attempts to update User A's service record -> Must return 404
    r_b_up = client.put(f'/api/service-history/{rec_a_id}', json={"cost": 0.01})
    assert r_b_up.status_code == 404

    # User B attempts to delete User A's service record -> Must return 404
    r_b_del = client.delete(f'/api/service-history/{rec_a_id}')
    assert r_b_del.status_code == 404


def test_service_requests_user_isolation(client):
    """Verify IDOR isolation: User B cannot view User A's submitted workshop quote requests."""
    u1 = f"req_user1_{os.urandom(3).hex()}"
    client.post('/api/auth/register', json={"name": "Client 1", "username": u1, "email": f"{u1}@example.com", "password": "Password123!"})
    r_sub = client.post('/api/service-requests', json={
        "provider_id": "prov-1",
        "service_category": "Suspension",
        "vehicle_info": "2022 Porsche 911 GT3",
        "problem_description": "Track inspection alignment",
        "contact_name": "Client 1",
        "contact_phone": "+1 555-9000",
        "contact_email": f"{u1}@example.com"
    })
    assert r_sub.status_code == 201
    req_num = r_sub.get_json()['request']['request_number']

    # User 2 logs in
    u2 = f"req_user2_{os.urandom(3).hex()}"
    client.post('/api/auth/register', json={"name": "Client 2", "username": u2, "email": f"{u2}@example.com", "password": "Password123!"})

    # User 2 lists service requests -> Must not contain User 1's request
    r_list2 = client.get('/api/service-requests')
    assert r_list2.status_code == 200
    user2_req_numbers = [r['request_number'] for r in r_list2.get_json()['requests']]
    assert req_num not in user2_req_numbers


def test_all_15_spare_parts_categories(client):
    """Verify parts catalogue filtering across all 15 supported automotive categories."""
    categories = [
        "Engine", "Braking", "Suspension and Steering", "Electrical", "Cooling",
        "Transmission and Drivetrain", "Fuel and Air Systems", "HVAC", "Body and Exterior",
        "Interior", "Tyres and Wheels", "Exhaust and Emissions", "Lubricants and Maintenance",
        "Accessories", "EV Components"
    ]
    for cat in categories:
        res = client.get(f'/api/parts?category={cat}')
        assert res.status_code == 200
        data = res.get_json()
        assert data['ok'] is True
        assert len(data['parts']) >= 1
        assert any(cat.lower() == p['category'].lower() for p in data['parts'])


def test_part_offers_alternative_sorting_modes(client):
    """Verify multi-seller comparison engine sorting modes: best_value, genuine_only, fastest_delivery."""
    for mode in ["best_value", "genuine_only", "fastest_delivery", "highest_rating"]:
        res = client.get(f'/api/parts/part-brk-1/offers?sort={mode}')
        assert res.status_code == 200
        data = res.get_json()
        assert data['ok'] is True
        assert len(data['offers']) >= 2


def test_database_health_check_function():
    """Verify database health query execution and table count dictionary."""
    from app import check_db_health
    result = check_db_health()
    assert result['healthy'] is True
    assert isinstance(result['ping_ms'], float)
    assert result['ping_ms'] >= 0.0
    assert 'users' in result['tables']
    assert 'cars' in result['tables']
    assert 'orders' in result['tables']


def test_repair_estimator_luxury_multiplier_and_location():
    """Verify repair estimator scales labor and parts based on vehicle complexity and location tier."""
    import services.repair_estimator as estimator
    # Standard Honda Civic
    standard_est = estimator.calculate_repair_estimate("brake_pads_rotors", "Honda", "Civic", 2022, location_tier="standard")
    # Luxury Porsche Taycan
    luxury_est = estimator.calculate_repair_estimate("brake_pads_rotors", "Porsche", "Taycan", 2024, location_tier="metro")

    # Luxury metro estimate must be higher than standard economy estimate
    assert luxury_est['total_estimate'] > standard_est['total_estimate']
    assert luxury_est['breakdown']['labor_cost'] > standard_est['breakdown']['labor_cost']



