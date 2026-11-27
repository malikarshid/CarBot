"""
CarBot Contact & Email Service Automated Tests
Validates owner contact endpoints, input validation, honeypot defense,
rate limiting, email formatting, and database models.
Owner: Arshid Ahmad Malik
"""

import os
import json
import pytest
from app import app, CONTACT_RATE_LIMITS, VALID_CONTACT_REASONS
import database
import services.email_service as email_service


@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


@pytest.fixture(autouse=True)
def clear_contact_rate_limits():
    """Reset rate limiter state before each test."""
    CONTACT_RATE_LIMITS.clear()


def test_owner_info_api(client):
    """Verify owner public metadata endpoint returns Arshid Ahmad Malik with updated ECE engineer credentials."""
    res = client.get('/api/owner-info')
    assert res.status_code == 200
    data = res.get_json()
    assert data['ok'] is True
    assert data['owner_name'] == 'Arshid Ahmad Malik'
    assert data['owner_mobile'] == '+91-9682397579'
    assert data['owner_profession'] == 'Electronics and Communication (ECE) Engineer'
    assert data['owner_position'] == 'Platform Owner & Lead Developer'
    assert 'owner_email' in data
    assert 'whatsapp_url' in data
    assert data['whatsapp_url'] == 'https://wa.me/919682397579'
    assert data['version'] == '2.4.0'


def test_contact_reasons_api(client):
    """Verify contact reasons endpoint lists all 9 standard options."""
    res = client.get('/api/contact/reasons')
    assert res.status_code == 200
    data = res.get_json()
    assert data['ok'] is True
    reasons = data['reasons']
    assert len(reasons) == 9
    assert "Business Collaboration" in reasons
    assert "General Inquiry" in reasons
    assert "Technical Support" in reasons


def test_contact_submission_success(client, monkeypatch):
    """Test valid inquiry submission, database persistence, and success message."""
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
        "name": "Vikram Malhotra",
        "email": "vikram.malhotra@autotech.example.com",
        "mobile": "+91-9876543210",
        "subject": "Platform Licensing and OEM Partnership",
        "reason": "Business Collaboration",
        "message": "We reviewed the CarBot telemetry architecture and would like to schedule a demonstration regarding fleet integration."
    }
    res = client.post('/api/contact', data=json.dumps(payload), content_type='application/json')
    assert res.status_code == 201
    data = res.get_json()
    assert data['ok'] is True
    assert "Arshid Ahmad Malik" in data['message']
    assert 'inquiry_id' in data

    # Verify database persistence
    inquiries = database.get_contact_inquiries(limit=5)
    assert len(inquiries) > 0
    latest = inquiries[0]
    assert latest['name'] == "Vikram Malhotra"
    assert latest['email'] == "vikram.malhotra@autotech.example.com"
    assert latest['reason'] == "Business Collaboration"


def test_contact_submission_validation_errors(client):
    """Test comprehensive field validation rules."""
    base = {
        "name": "Jane Doe",
        "email": "jane@example.com",
        "mobile": "+1-555-0199",
        "subject": "Feature Inquiry",
        "reason": "Feature Request",
        "message": "Can you provide CAN bus streaming integration?"
    }

    # 1. Invalid Name (too short)
    p = dict(base, name="J")
    res = client.post('/api/contact', data=json.dumps(p), content_type='application/json')
    assert res.status_code == 400
    assert "Full Name is required" in res.get_json()['error']

    # 2. Invalid Email format
    p = dict(base, email="not-an-email")
    res = client.post('/api/contact', data=json.dumps(p), content_type='application/json')
    assert res.status_code == 400
    assert "valid email address is required" in res.get_json()['error']

    # 3. Invalid Mobile format
    p = dict(base, mobile="abc")
    res = client.post('/api/contact', data=json.dumps(p), content_type='application/json')
    assert res.status_code == 400
    assert "valid mobile/contact number is required" in res.get_json()['error']

    # 4. Invalid Reason
    p = dict(base, reason="NonExistentReason")
    res = client.post('/api/contact', data=json.dumps(p), content_type='application/json')
    assert res.status_code == 400
    assert "Invalid reason for contact" in res.get_json()['error']

    # 5. Invalid Message (too short)
    p = dict(base, message="Hi")
    res = client.post('/api/contact', data=json.dumps(p), content_type='application/json')
    assert res.status_code == 400
    assert "Detailed message is required" in res.get_json()['error']


def test_contact_honeypot_spam_defense(client):
    """Verify honeypot field traps bots silently without writing to DB."""
    payload = {
        "name": "Spam Bot",
        "email": "bot@spammer.example.com",
        "mobile": "+1-800-555-SPAM",
        "subject": "Buy cheap backlinks now",
        "reason": "General Inquiry",
        "message": "This is an automated spam message that should be caught by honeypot.",
        "website_hp": "http://spamsite.example.com"
    }
    res = client.post('/api/contact', data=json.dumps(payload), content_type='application/json')
    assert res.status_code == 200
    data = res.get_json()
    assert data['ok'] is True

    # Confirm spam was NOT inserted into contact_inquiries
    inquiries = database.get_contact_inquiries(limit=10)
    names = [i['name'] for i in inquiries]
    assert "Spam Bot" not in names


def test_contact_rate_limiting(client, monkeypatch):
    """Verify max 5 contact submissions per 10-minute window per IP."""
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
        "name": "Rate Test",
        "email": "ratetest@example.com",
        "mobile": "+1-555-0199",
        "subject": "Testing Rate Limit",
        "reason": "Technical Support",
        "message": "Testing the submission rate limit threshold."
    }

    # First 5 should succeed
    for _ in range(5):
        res = client.post('/api/contact', data=json.dumps(payload), content_type='application/json')
        assert res.status_code == 201

    # 6th should be rejected with 429
    res6 = client.post('/api/contact', data=json.dumps(payload), content_type='application/json')
    assert res6.status_code == 429
    assert "Rate limit exceeded" in res6.get_json()['error']


def test_email_service_notification_formatting(monkeypatch):
    """Verify email service generates plain and HTML templates cleanly and returns accurate simulated semantics."""
    monkeypatch.delenv("SMTP_PASSWORD", raising=False)
    monkeypatch.delenv("EMAIL_PASSWORD", raising=False)

    inquiry_data = {
        "inquiry_id": 999,
        "name": "Sarah Connor",
        "email": "sarah.connor@sky.example.com",
        "mobile": "+1-310-555-0144",
        "subject": "Autonomous Vehicle Defense Protocol",
        "reason": "Project Discussion",
        "message": "Interested in evaluating CarBot diagnostics engine for edge computing integration.",
        "ip_address": "192.168.1.100"
    }

    result = email_service.send_owner_contact_notification(inquiry_data)
    # Corrected simulated delivery semantics: success and delivered MUST be False when SMTP is not configured
    assert result['success'] is False
    assert result['delivered'] is False
    assert result['status'] == 'simulated'
    assert result['mode'] == 'simulated'
    assert result['inquiry_id'] == 999
    assert "not configured" in result['message'].lower()


def test_simulated_delivery_never_sets_email_sent_in_db(client, monkeypatch):
    """Verify contact inquiry is persisted but email_sent remains 0 when SMTP is simulated or unconfigured."""
    monkeypatch.delenv("SMTP_PASSWORD", raising=False)
    monkeypatch.delenv("EMAIL_PASSWORD", raising=False)

    payload = {
        "name": "Alex Mercer",
        "email": "alex.mercer@prototype.example.com",
        "mobile": "+1-212-555-0199",
        "subject": "Simulation State Integrity Test",
        "reason": "Technical Support",
        "message": "Verifying that email_sent strictly remains 0 during unconfigured or simulated delivery."
    }
    res = client.post('/api/contact', data=json.dumps(payload), content_type='application/json')
    assert res.status_code == 201
    data = res.get_json()
    assert data['ok'] is True
    assert data['email_delivered'] is False
    assert data['delivery_status'] == 'simulated'
    inquiry_id = data['inquiry_id']

    # Database verification: email_sent MUST be 0
    inquiries = database.get_contact_inquiries(limit=50)
    match = [i for i in inquiries if i['id'] == inquiry_id]
    assert len(match) == 1
    assert match[0]['email_sent'] == 0


def test_mocked_smtp_success_updates_email_sent(client, monkeypatch):
    """Verify that genuine SMTP 250 acceptance sets email_sent = 1 and returns email_delivered = True."""
    class MockSMTP:
        def __init__(self, host, port, timeout=15):
            pass
        def ehlo(self):
            return (250, b'smtp.test.example at your service')
        def starttls(self, context=None):
            return (220, b'Ready to start TLS')
        def login(self, user, password):
            return (235, b'2.7.0 Accepted')
        def sendmail(self, from_addr, to_addrs, msg):
            return {}
        def quit(self):
            return (221, b'Bye')
        def close(self):
            pass

    import smtplib
    monkeypatch.setattr(smtplib, "SMTP", MockSMTP)
    monkeypatch.setenv("SMTP_HOST", "smtp.test.example.com")
    monkeypatch.setenv("SMTP_PORT", "587")
    monkeypatch.setenv("SMTP_USERNAME", "test_user@example.com")
    monkeypatch.setenv("SMTP_PASSWORD", "test_password_123")
    monkeypatch.setenv("SMTP_FROM", "test_user@example.com")
    monkeypatch.setenv("SMTP_USE_TLS", "true")

    payload = {
        "name": "Diana Prince",
        "email": "diana.prince@themyscira.example.com",
        "mobile": "+1-202-555-0188",
        "subject": "Mocked Genuine SMTP Delivery Test",
        "reason": "Business Collaboration",
        "message": "Verifying genuine SMTP acceptance sets email_sent to 1 and returns email_delivered True."
    }
    res = client.post('/api/contact', data=json.dumps(payload), content_type='application/json')
    assert res.status_code == 201
    data = res.get_json()
    assert data['ok'] is True
    assert data['email_delivered'] is True
    assert data['delivery_status'] == 'delivered'
    inquiry_id = data['inquiry_id']

    # Database verification: email_sent MUST be 1
    inquiries = database.get_contact_inquiries(limit=50)
    match = [i for i in inquiries if i['id'] == inquiry_id]
    assert len(match) == 1
    assert match[0]['email_sent'] == 1


def test_smtp_failure_preserves_inquiry_and_sets_email_sent_zero(client, monkeypatch):
    """Verify that SMTP authentication or connection failure leaves inquiry safely in SQLite with email_sent = 0."""
    class FailingSMTP:
        def __init__(self, host, port, timeout=15):
            pass
        def ehlo(self):
            return (250, b'smtp.test.example')
        def starttls(self, context=None):
            return (220, b'Ready')
        def login(self, user, password):
            import smtplib
            raise smtplib.SMTPAuthenticationError(535, b'5.7.8 BadCredentials')
        def close(self):
            pass

    import smtplib
    monkeypatch.setattr(smtplib, "SMTP", FailingSMTP)
    monkeypatch.setenv("SMTP_HOST", "smtp.test.example.com")
    monkeypatch.setenv("SMTP_PORT", "587")
    monkeypatch.setenv("SMTP_USERNAME", "test_user@example.com")
    monkeypatch.setenv("SMTP_PASSWORD", "wrong_password")

    payload = {
        "name": "Bruce Wayne",
        "email": "bruce.wayne@wayne.example.com",
        "mobile": "+1-212-555-0199",
        "subject": "SMTP Failure Resilience Check",
        "reason": "General Inquiry",
        "message": "Testing that authentication failure preserves inquiry in database with email_sent = 0."
    }
    res = client.post('/api/contact', data=json.dumps(payload), content_type='application/json')
    assert res.status_code == 201
    data = res.get_json()
    assert data['ok'] is True
    assert data['email_delivered'] is False
    assert data['delivery_status'] == 'failed'
    inquiry_id = data['inquiry_id']

    # Database verification: inquiry MUST exist and email_sent MUST be 0
    inquiries = database.get_contact_inquiries(limit=50)
    match = [i for i in inquiries if i['id'] == inquiry_id]
    assert len(match) == 1
    assert match[0]['email_sent'] == 0


def test_database_settings_and_activity_audit():
    """Test app_settings and user_activity database helpers."""
    # Settings test
    database.set_app_setting("platform_mode", "production_rc", "Active platform operational mode")
    val = database.get_app_setting("platform_mode")
    assert val == "production_rc"

    # User activity test
    act_id = database.log_user_activity("CONTACT_SUBMITTED", user_id=None, details={"ref": 999}, ip_address="127.0.0.1")
    assert act_id > 0
