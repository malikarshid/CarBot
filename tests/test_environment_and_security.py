"""
CarBot Environment Configuration & Production Security Tests
Verifies environment variable loading hierarchy, production secret validation,
and SMTP configuration alias support.
Owner: Arshid Ahmad Malik
"""

import os
import subprocess
import sys
import tempfile
import pytest
from services.email_service import get_smtp_config, is_smtp_configured


def test_smtp_configuration_aliases(monkeypatch):
    """Verify SMTP_* aliases take precedence over EMAIL_* while EMAIL_* remains supported."""
    # Test 1: Only EMAIL_* set
    monkeypatch.delenv("SMTP_HOST", raising=False)
    monkeypatch.delenv("SMTP_PORT", raising=False)
    monkeypatch.delenv("SMTP_USERNAME", raising=False)
    monkeypatch.delenv("SMTP_PASSWORD", raising=False)
    monkeypatch.delenv("SMTP_FROM", raising=False)
    monkeypatch.delenv("SMTP_USE_TLS", raising=False)

    monkeypatch.setenv("EMAIL_HOST", "smtp.email.example.com")
    monkeypatch.setenv("EMAIL_PORT", "465")
    monkeypatch.setenv("EMAIL_USER", "email_user@example.com")
    monkeypatch.setenv("EMAIL_PASSWORD", "email_secret")
    monkeypatch.setenv("EMAIL_FROM", "email_from@example.com")
    monkeypatch.setenv("EMAIL_SECURE", "true")

    cfg1 = get_smtp_config()
    assert cfg1["host"] == "smtp.email.example.com"
    assert cfg1["port"] == 465
    assert cfg1["user"] == "email_user@example.com"
    assert cfg1["password"] == "email_secret"
    assert cfg1["from_email"] == "email_from@example.com"
    assert cfg1["secure"] is True
    assert is_smtp_configured() is True

    # Test 2: SMTP_* aliases set (should override EMAIL_*)
    monkeypatch.setenv("SMTP_HOST", "smtp.provider.example.com")
    monkeypatch.setenv("SMTP_PORT", "587")
    monkeypatch.setenv("SMTP_USERNAME", "smtp_user@example.com")
    monkeypatch.setenv("SMTP_PASSWORD", "smtp_secret")
    monkeypatch.setenv("SMTP_FROM", "smtp_from@example.com")
    monkeypatch.setenv("SMTP_USE_TLS", "false")

    cfg2 = get_smtp_config()
    assert cfg2["host"] == "smtp.provider.example.com"
    assert cfg2["port"] == 587
    assert cfg2["user"] == "smtp_user@example.com"
    assert cfg2["password"] == "smtp_secret"
    assert cfg2["from_email"] == "smtp_from@example.com"
    assert cfg2["secure"] is False


def test_environment_loader_hierarchy():
    """
    Test environment loader isolation:
    1. OS env variable is not overwritten by .env files.
    2. backend/.env takes priority over root .env.
    3. Root .env serves as fallback for unconfigured keys.
    """
    with tempfile.TemporaryDirectory() as tmpdir:
        backend_dir = os.path.join(tmpdir, "backend")
        os.makedirs(backend_dir, exist_ok=True)

        backend_env = os.path.join(backend_dir, ".env")
        root_env = os.path.join(tmpdir, ".env")

        with open(backend_env, "w", encoding="utf-8") as f:
            f.write("SHARED_VAR=backend_val\nBACKEND_ONLY=from_backend\nOS_VAR=backend_ignored\n")

        with open(root_env, "w", encoding="utf-8") as f:
            f.write("SHARED_VAR=root_val\nROOT_ONLY=from_root\nOS_VAR=root_ignored\n")

        runner_script = os.path.join(tmpdir, "check_loader.py")
        code = f"""
import os
from dotenv import load_dotenv

# Simulate loader logic
backend_path = r"{backend_env}"
root_path = r"{root_env}"

if os.path.isfile(backend_path):
    load_dotenv(backend_path, override=False)
if os.path.isfile(root_path):
    load_dotenv(root_path, override=False)

print(os.environ.get("SHARED_VAR"))
print(os.environ.get("BACKEND_ONLY"))
print(os.environ.get("ROOT_ONLY"))
print(os.environ.get("OS_VAR"))
"""
        with open(runner_script, "w", encoding="utf-8") as f:
            f.write(code)

        env = dict(os.environ, OS_VAR="original_os_value")
        res = subprocess.run([sys.executable, runner_script], capture_output=True, text=True, env=env)
        assert res.returncode == 0
        lines = res.stdout.strip().splitlines()

        assert lines[0] == "backend_val"       # backend/.env took priority over root .env
        assert lines[1] == "from_backend"      # backend_only populated
        assert lines[2] == "from_root"         # root_only fallback populated
        assert lines[3] == "original_os_value" # OS env was not overwritten


def test_production_secret_enforcement_missing():
    """Verify application raises RuntimeError when FLASK_ENV=production and SECRET_KEY is missing."""
    code = """
import os
os.environ['FLASK_ENV'] = 'production'
# Disable dotenv loading so backend/.env does not auto-populate SECRET_KEY
import dotenv
dotenv.load_dotenv = lambda *args, **kwargs: None
if 'SECRET_KEY' in os.environ:
    del os.environ['SECRET_KEY']
import app
"""
    res = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
    assert res.returncode != 0
    assert "Production security halt: SECRET_KEY environment variable is missing" in res.stderr


def test_production_secret_enforcement_insecure_or_short():
    """Verify application raises RuntimeError when FLASK_ENV=production and SECRET_KEY is weak or placeholder."""
    code = """
import os
os.environ['FLASK_ENV'] = 'production'
os.environ['SECRET_KEY'] = 'short_key'
import app
"""
    res = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
    assert res.returncode != 0
    assert "Production security halt: SECRET_KEY environment variable is missing, insecure, or too short" in res.stderr


def test_production_secret_enforcement_strong_key():
    """Verify application boots successfully when FLASK_ENV=production and SECRET_KEY is strong (>=32 chars)."""
    code = """
import os
os.environ['FLASK_ENV'] = 'production'
os.environ['SECRET_KEY'] = 'a9f7e8b6c4d2e1f0a9b8c7d6e5f4a3b2c1d0e9f8a7b6c5d4e3f2a1b0c9d8e7f6'
import app
assert app.app.secret_key == 'a9f7e8b6c4d2e1f0a9b8c7d6e5f4a3b2c1d0e9f8a7b6c5d4e3f2a1b0c9d8e7f6'
print('PRODUCTION_BOOT_OK')
"""
    res = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
    assert res.returncode == 0
    assert "PRODUCTION_BOOT_OK" in res.stdout


def test_api_endpoint_exact_and_diagnostic_tolerance():
    """
    Verify exact API endpoints return HTTP 200 with valid JSON,
    and diagnostic string inputs (containing backslashes or verification arrows)
    are gracefully normalized without crashing or failing.
    """
    import app as app_module
    client = app_module.app.test_client()

    # 1. Standard exact GET /api/health
    res_health = client.get('/api/health')
    assert res_health.status_code == 200
    data_health = res_health.get_json()
    assert data_health['status'] == 'healthy'
    assert data_health['version'] == '2.4.0'

    # 2. Standard exact GET /api/owner-info
    res_owner = client.get('/api/owner-info')
    assert res_owner.status_code == 200
    data_owner = res_owner.get_json()
    assert data_owner['ok'] is True
    assert data_owner['owner_name'] == 'Arshid Ahmad Malik'
    assert data_owner['owner_profession'] == 'Electronics and Communication (ECE) Engineer'

    # 3. Unknown API endpoint returns HTTP 404 with clean URL path
    res_unknown = client.get('/api/completely-unknown-route')
    assert res_unknown.status_code == 404
    data_unknown = res_unknown.get_json()
    assert data_unknown['ok'] is False
    assert data_unknown['error'] == "API endpoint '/api/completely-unknown-route' not found."

    # 4. Diagnostic utility strings with backslashes and appended verification descriptions
    res_diag_health = client.get('/api\\health → → HTTP 200 (version: 2.4.0, status: healthy).')
    assert res_diag_health.status_code == 200
    data_diag_health = res_diag_health.get_json()
    assert data_diag_health['status'] == 'healthy'

    res_diag_owner = client.get('/api\\owner-info → → HTTP 200 (Arshid Ahmad Malik, Electronics and Communication (ECE) Engineer, +91-9682397579).')
    assert res_diag_owner.status_code == 200
    data_diag_owner = res_diag_owner.get_json()
    assert data_diag_owner['ok'] is True
    assert data_diag_owner['owner_name'] == 'Arshid Ahmad Malik'

