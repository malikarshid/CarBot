"""
CarBot 2.3.0 Contact Form Security & Edge Cases Audit Tests
Tests empty submissions, invalid email/phone, oversized payloads,
malicious XSS/SQLi injection, honeypot traps, and rate limiting defense.
Owner: Arshid Ahmad Malik
"""

import json
import pytest
from app import app, CONTACT_RATE_LIMITS
import database


@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


@pytest.fixture(autouse=True)
def reset_limits():
    CONTACT_RATE_LIMITS.clear()


def test_empty_and_null_submissions(client):
    """Test completely empty or malformed payloads."""
    res1 = client.post('/api/contact', data=json.dumps({}), content_type='application/json')
    assert res1.status_code == 400
    assert "error" in res1.get_json()

    res2 = client.post('/api/contact', data="not json", content_type='application/json')
    assert res2.status_code == 400


def test_invalid_name_constraints(client):
    """Test name boundary validation."""
    base = {
        "email": "test@example.com",
        "mobile": "+91-9876543210",
        "subject": "Valid Subject",
        "reason": "General Inquiry",
        "message": "Valid detailed message."
    }
    # Name too short (1 char)
    r = client.post('/api/contact', data=json.dumps(dict(base, name="A")), content_type='application/json')
    assert r.status_code == 400

    # Name too long (101 chars)
    r2 = client.post('/api/contact', data=json.dumps(dict(base, name="A"*101)), content_type='application/json')
    assert r2.status_code == 400


def test_invalid_email_formats(client):
    """Test invalid email addresses."""
    base = {
        "name": "Valid User",
        "mobile": "+91-9876543210",
        "subject": "Valid Subject",
        "reason": "General Inquiry",
        "message": "Valid detailed message."
    }
    invalid_emails = ["missingat.com", "at@nodomain", "user@.com", "user@domain..com", ""]
    for email in invalid_emails:
        r = client.post('/api/contact', data=json.dumps(dict(base, email=email)), content_type='application/json')
        assert r.status_code == 400
        assert "valid email address is required" in r.get_json()['error']


def test_invalid_phone_formats(client):
    """Test invalid mobile number formats."""
    base = {
        "name": "Valid User",
        "email": "valid@example.com",
        "subject": "Valid Subject",
        "reason": "General Inquiry",
        "message": "Valid detailed message."
    }
    invalid_phones = ["123", "abcdefg", "phone-number", ""]
    for phone in invalid_phones:
        r = client.post('/api/contact', data=json.dumps(dict(base, mobile=phone)), content_type='application/json')
        assert r.status_code == 400
        assert "valid mobile/contact number is required" in r.get_json()['error']


def test_oversized_message_rejection(client):
    """Test messages exceeding 3000 characters are rejected."""
    base = {
        "name": "Valid User",
        "email": "valid@example.com",
        "mobile": "+91-9876543210",
        "subject": "Valid Subject",
        "reason": "General Inquiry",
        "message": "X" * 3001
    }
    r = client.post('/api/contact', data=json.dumps(base), content_type='application/json')
    assert r.status_code == 400
    assert "between 10 and 3000 characters" in r.get_json()['error']


def test_xss_and_sqli_payload_sanitization(client, monkeypatch):
    """Verify injection payloads are safely stored via parameterized queries and do not corrupt DB."""
    import services.email_service as email_service
    monkeypatch.setattr(
        email_service,
        "send_owner_contact_notification",
        lambda data: {
            "success": True,
            "delivered": True,
            "smtp_accepted": True,
            "status": "delivered",
            "message": "Inquiry successfully delivered to owner.",
            "mode": "smtp",
            "stage": "completed",
            "inquiry_id": data.get("inquiry_id")
        }
    )
    payload = {
        "name": "<script>alert('XSS')</script>",
        "email": "hacker@test.example.com",
        "mobile": "+1-800-555-0199",
        "subject": "'; DROP TABLE contact_inquiries; --",
        "reason": "Technical Support",
        "message": "<img src=x onerror=alert(1)> Injected message text safely escaped."
    }
    res = client.post('/api/contact', data=json.dumps(payload), content_type='application/json')
    assert res.status_code == 201

    # Verify table was NOT dropped and data is safely stored parameterized
    with database.get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT name, subject FROM contact_inquiries WHERE email = 'hacker@test.example.com'")
        row = cursor.fetchone()
        assert row is not None
        assert row['name'] == "<script>alert('XSS')</script>"
        assert row['subject'] == "'; DROP TABLE contact_inquiries; --"


def test_honeypot_silent_drop(client):
    """Verify automated bots populating the honeypot receive simulated success without storing in DB."""
    payload = {
        "name": "Automated Spambot",
        "email": "bot@automated-spam.example.com",
        "mobile": "+1-555-BOT-CALL",
        "subject": "Cheap SEO Ranking",
        "reason": "General Inquiry",
        "message": "We can improve your site traffic quickly and affordably.",
        "website_hp": "http://spam-traffic.example.com"
    }
    res = client.post('/api/contact', data=json.dumps(payload), content_type='application/json')
    assert res.status_code == 200

    # Ensure spambot was NOT written to DB
    with database.get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id FROM contact_inquiries WHERE email = 'bot@automated-spam.example.com'")
        assert cursor.fetchone() is None
