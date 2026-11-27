"""
CarBot Neon PostgreSQL Live CRUD & Persistence Verification Script.
Tests:
1. Active PostgreSQL engine detection.
2. Verification of all 11 tables and record counts.
3. User registration and authentication.
4. Vehicle garage CRUD (insert, query, update, delete).
5. Cross-connection persistence test.
6. Transaction rollback safety test.
7. Contact inquiry submission.
8. Flask /api/health endpoint reporting PostgreSQL (Connected).
"""

import sys
import os
import uuid
from werkzeug.security import generate_password_hash, check_password_hash

# Ensure project root is in sys.path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import app
import database

def run_neon_live_verification():
    print("=" * 60)
    print("CARBOT - NEON POSTGRESQL LIVE INTEGRATION & CRUD VERIFICATION")
    print("=" * 60)

    # 1. Check Backend
    backend = database.get_database_backend()
    print(f"1. Active Database Engine: {backend}")
    assert backend == 'postgres', f"Expected postgres backend, got {backend}"
    print("   [PASS] PostgreSQL engine active via DATABASE_URL.")

    # 2. Check All 11 Tables in Neon
    print("\n2. Checking All 11 PostgreSQL Tables & Record Counts:")
    tables = [
        "users", "cars", "orders", "parts", "part_offers",
        "service_providers", "service_requests", "service_history",
        "contact_inquiries", "user_activity", "app_settings"
    ]
    with database.get_db() as conn:
        cursor = conn.cursor()
        for tbl in tables:
            cursor.execute(f"SELECT COUNT(*) as count FROM {tbl};")
            row = cursor.fetchone()
            cnt = row['count']
            print(f"   - Table '{tbl:<18}': {cnt:>5} records")
            assert cnt >= 0, f"Table {tbl} query failed"
    print("   [PASS] All 11 tables verified accessible in Neon PostgreSQL.")

    # 3. User Registration & Auth Test
    print("\n3. Testing User Registration & Authentication:")
    test_uid = uuid.uuid4().hex[:8]
    test_username = f"neon_test_{test_uid}"
    test_email = f"neon_{test_uid}@example.com"
    test_password = "SecureNeonTestPassword2026!"
    hashed_pw = generate_password_hash(test_password)

    user_id = None
    with database.get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO users (username, email, password_hash, full_name)
            VALUES (?, ?, ?, ?)
        """, (test_username, test_email, hashed_pw, "Neon Test User"))
        user_id = cursor.lastrowid
        conn.commit()

    assert user_id is not None, "Failed to get user_id from INSERT"
    print(f"   [PASS] User created with ID: {user_id}")

    # Authenticate user from a fresh connection
    with database.get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
        fetched_user = cursor.fetchone()
        assert fetched_user is not None
        assert fetched_user['username'] == test_username
        assert check_password_hash(fetched_user['password_hash'], test_password)
    print("   [PASS] User retrieved & authenticated successfully from new connection.")

    # 4. Vehicle Garage CRUD Test
    print("\n4. Testing Vehicle Garage CRUD in Neon:")
    car_id = None
    with database.get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO cars (user_id, make, model, year, mileage, engine, color, license_plate, notes, status)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (user_id, "Aston Martin", "Vantage", 2024, 5000, "4.0L V8", "Racing Green", f"NEON-{test_uid[:4].upper()}", "Telemetry OK", "Good"))
        car_id = cursor.lastrowid
        conn.commit()

    assert car_id is not None
    print(f"   [PASS] Vehicle inserted with ID: {car_id}")

    # Update Vehicle
    with database.get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("UPDATE cars SET mileage = 5500, notes = 'First 500km inspection complete' WHERE id = ?", (car_id,))
        conn.commit()

    # Query updated vehicle
    car = database.get_car_by_id(car_id, user_id=user_id)
    assert car is not None
    assert car['mileage'] == 5500
    assert car['notes'] == 'First 500km inspection complete'
    print(f"   [PASS] Vehicle updated & verified via database.get_car_by_id(): {car['make']} {car['model']}")

    # 5. Cross-Connection Persistence Verification
    print("\n5. Verifying Cross-Connection Persistence:")
    # Open connection A to write
    with database.get_db() as conn_a:
        cursor_a = conn_a.cursor()
        cursor_a.execute("UPDATE cars SET color = 'Apex Blue' WHERE id = ?", (car_id,))
        conn_a.commit()
    # Open connection B to read
    with database.get_db() as conn_b:
        cursor_b = conn_b.cursor()
        cursor_b.execute("SELECT color FROM cars WHERE id = ?", (car_id,))
        read_car = cursor_b.fetchone()
        assert read_car['color'] == 'Apex Blue'
    print("   [PASS] Changes committed in Connection A persist across independent Connection B.")

    # 6. Transaction Rollback Safety Test
    print("\n6. Verifying Transaction Rollback on Failure:")
    try:
        with database.get_db() as conn_fail:
            cursor_fail = conn_fail.cursor()
            cursor_fail.execute("UPDATE cars SET color = 'ShouldRollback' WHERE id = ?", (car_id,))
            # Intentionally cause an error
            cursor_fail.execute("SELECT * FROM non_existent_table_for_rollback_test;")
            conn_fail.commit()
    except Exception:
        pass  # Expected error

    with database.get_db() as conn_check:
        cursor_check = conn_check.cursor()
        cursor_check.execute("SELECT color FROM cars WHERE id = ?", (car_id,))
        row_check = cursor_check.fetchone()
        assert row_check['color'] == 'Apex Blue', f"Rollback failed: expected 'Apex Blue', got '{row_check['color']}'"
    print("   [PASS] Transaction rollback safely preserved state; no phantom updates occurred.")

    # 7. Contact Inquiry Submission Test
    print("\n7. Testing Contact Inquiry Submission in Neon:")
    inquiry_id = None
    with database.get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO contact_inquiries (name, email, mobile, subject, reason, message, email_sent, status, ip_address)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (f"Neon Tester {test_uid}", f"tester_{test_uid}@example.com", "+1-555-0199", "Platform Verification", "General Inquiry", "Neon verification inquiry", 1, "Delivered", "127.0.0.1"))
        inquiry_id = cursor.lastrowid
        conn.commit()

    assert inquiry_id is not None
    print(f"   [PASS] Contact inquiry recorded with ID: {inquiry_id}")

    # 8. Clean up test records
    print("\n8. Cleaning Up Verification Test Records:")
    with database.get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM contact_inquiries WHERE id = ?", (inquiry_id,))
        cursor.execute("DELETE FROM cars WHERE user_id = ?", (user_id,))
        cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
        conn.commit()
    print("   [PASS] Test records cleaned up successfully.")

    # 9. Verify Flask /api/health
    print("\n9. Testing Flask /api/health Endpoint:")
    with app.app.test_client() as client:
        res = client.get('/api/health')
        assert res.status_code == 200
        data = res.get_json()
        print(f"   Response Status : {res.status_code}")
        print(f"   Database Status : {data.get('database')}")
        print(f"   App Status      : {data.get('status')}")
        assert data.get('database') == 'PostgreSQL (Connected)'
        assert data.get('status') == 'healthy'
    print("   [PASS] /api/health reports 'PostgreSQL (Connected)' and 'healthy'.")

    print("\n" + "=" * 60)
    print("ALL NEON POSTGRESQL LIVE VERIFICATION CHECKS PASSED!")
    print("=" * 60)

if __name__ == "__main__":
    run_neon_live_verification()
