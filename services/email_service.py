"""
CarBot Email Notification Service
Handles secure, authenticated SMTP dispatch and transactional notifications for the CarBot platform.
Owner: Arshid Ahmad Malik
"""

import os
import smtplib
import socket
import ssl
import logging
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import Dict, Any, Optional

logger = logging.getLogger("CarBot.EmailService")

def _init_env() -> None:
    """Load backend/.env once at module import if not already populated in os.environ."""
    try:
        from dotenv import load_dotenv
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        backend_env = os.path.join(base_dir, 'backend', '.env')
        root_env = os.path.join(base_dir, '.env')
        if os.path.isfile(backend_env):
            load_dotenv(backend_env, override=False)
        if os.path.isfile(root_env):
            load_dotenv(root_env, override=False)
    except Exception:
        pass

_init_env()

def _sanitize_error_message(err_msg: str, password: str = "") -> str:
    """Strip passwords and sensitive tokens from error strings before logging or returning."""
    if not err_msg:
        return "Unknown error"
    if password:
        if password in err_msg:
            err_msg = err_msg.replace(password, "[REDACTED]")
        clean_pw = password.replace(' ', '')
        if clean_pw and clean_pw in err_msg:
            err_msg = err_msg.replace(clean_pw, "[REDACTED]")
    return err_msg

# Owner profile metadata
OWNER_NAME = os.environ.get('OWNER_NAME', 'Arshid Ahmad Malik')
OWNER_PROFESSION = os.environ.get('OWNER_PROFESSION', 'Electronics and Communication (ECE) Engineer')
OWNER_POSITION = os.environ.get('OWNER_POSITION', 'Platform Owner & Lead Developer')
OWNER_EMAIL = os.environ.get('OWNER_EMAIL', 'malikarshid01430@gmail.com')
OWNER_MOBILE = os.environ.get('OWNER_MOBILE', '+91-9682397579')

# Configuration via server environment variables with dual SMTP_* and EMAIL_* alias support
def get_smtp_config() -> Dict[str, Any]:
    """
    Retrieve resolved SMTP configuration supporting both SMTP_* and EMAIL_* environment variables.
    SMTP_* takes priority if both are specified.
    """
    if 'PYTEST_CURRENT_TEST' not in os.environ and not (os.environ.get('SMTP_PASSWORD') or os.environ.get('EMAIL_PASSWORD')):
        _init_env()

    host = os.environ.get('SMTP_HOST') or os.environ.get('EMAIL_HOST', '')
    port_val = os.environ.get('SMTP_PORT') or os.environ.get('EMAIL_PORT', '587')
    try:
        port = int(port_val)
    except (ValueError, TypeError):
        port = 587
    user = os.environ.get('SMTP_USERNAME') or os.environ.get('EMAIL_USER', '')
    if user:
        user = user.strip()
    raw_password = os.environ.get('SMTP_PASSWORD') or os.environ.get('EMAIL_PASSWORD', '')
    password = raw_password.strip() if raw_password else ''
    if host and 'gmail' in host.lower() and ' ' in password:
        clean_pw = password.replace(' ', '')
        if len(clean_pw) == 16:
            password = clean_pw
    from_email = os.environ.get('SMTP_FROM') or os.environ.get('EMAIL_FROM') or user or 'noreply@carbot.ai'
    if from_email:
        from_email = from_email.strip()
    raw_secure = os.environ.get('SMTP_USE_TLS') or os.environ.get('EMAIL_SECURE', 'true')
    secure = str(raw_secure).lower() in ('true', '1', 'yes')

    return {
        'host': host,
        'port': port,
        'user': user,
        'password': password,
        'from_email': from_email,
        'secure': secure
    }


def is_smtp_configured() -> bool:
    """Check if SMTP credentials are provided for live email sending."""
    cfg = get_smtp_config()
    return bool(cfg['host'] and cfg['user'] and cfg['password'])


# Module-level aliases for backward compatibility
_initial_cfg = get_smtp_config()
EMAIL_HOST = _initial_cfg['host']
EMAIL_PORT = _initial_cfg['port']
EMAIL_USER = _initial_cfg['user']
EMAIL_PASSWORD = _initial_cfg['password']
EMAIL_FROM = _initial_cfg['from_email']
EMAIL_SECURE = _initial_cfg['secure']


def send_owner_contact_notification(inquiry_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Format and deliver an inbound contact inquiry to the platform owner.
    Visitor email is used as Reply-To so the owner can reply directly.
    """
    name = inquiry_data.get('name', 'Anonymous')
    visitor_email = inquiry_data.get('email', '')
    mobile = inquiry_data.get('mobile', 'Not provided')
    subject = inquiry_data.get('subject', 'General Inquiry')
    reason = inquiry_data.get('reason', 'General Inquiry')
    message_body = inquiry_data.get('message', '')
    ip_addr = inquiry_data.get('ip_address', 'Unknown')
    inquiry_id = inquiry_data.get('inquiry_id', 'N/A')

    # 1. Prepare Plain Text Version
    text_content = f"""CarBot Platform Inbound Contact Inquiry [Ref #{inquiry_id}]
============================================================
From: {name}
Email (Reply-To): {visitor_email}
Mobile: {mobile}
Reason: {reason}
Subject: {subject}
Client IP: {ip_addr}

Message:
------------------------------------------------------------
{message_body}
------------------------------------------------------------

Sent via CarBot Automotive Platform (Owner: {OWNER_NAME})
"""

    # 2. Prepare Modern Luxury HTML Version
    html_content = f"""<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8">
  <title>New Inquiry - CarBot Platform</title>
</head>
<body style="margin: 0; padding: 24px; background-color: #080c14; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; color: #f1f5f9;">
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width: 620px; margin: 0 auto; background: #0f1523; border: 1px solid rgba(0, 229, 255, 0.2); border-radius: 12px; overflow: hidden; box-shadow: 0 10px 30px rgba(0,0,0,0.5);">
    <!-- Header -->
    <tr>
      <td style="background: linear-gradient(135deg, #001f3f 0%, #080c14 100%); padding: 24px 32px; border-bottom: 2px solid #00e5ff;">
        <table width="100%" cellpadding="0" cellspacing="0">
          <tr>
            <td>
              <h1 style="margin: 0; font-size: 22px; font-weight: 800; color: #00e5ff; letter-spacing: 0.1em; text-transform: uppercase;">CarBot</h1>
              <p style="margin: 4px 0 0; font-size: 13px; color: #94a3b8;">Automotive Platform • Direct Owner Inbound Notification</p>
            </td>
            <td align="right">
              <span style="display: inline-block; padding: 4px 10px; background: rgba(0, 229, 255, 0.15); border: 1px solid #00e5ff; border-radius: 6px; font-size: 11px; color: #00e5ff; font-weight: 700;">#{inquiry_id}</span>
            </td>
          </tr>
        </table>
      </td>
    </tr>

    <!-- Body -->
    <tr>
      <td style="padding: 32px;">
        <h2 style="margin: 0 0 16px; font-size: 18px; color: #f1f5f9; font-weight: 700;">New Contact Inquiry Received</h2>
        <p style="margin: 0 0 24px; font-size: 14px; color: #94a3b8; line-height: 1.5;">A visitor has submitted a message via the <strong>Connect With the Owner</strong> form on the CarBot platform.</p>

        <!-- Detail Table -->
        <table width="100%" cellpadding="8" cellspacing="0" style="background: rgba(16, 23, 38, 0.85); border-radius: 8px; border: 1px solid rgba(255, 255, 255, 0.08); margin-bottom: 24px; font-size: 13px;">
          <tr>
            <td width="30%" style="color: #64748b; font-weight: 600; border-bottom: 1px solid rgba(255,255,255,0.05);">Sender Name:</td>
            <td style="color: #f1f5f9; font-weight: 700; border-bottom: 1px solid rgba(255,255,255,0.05);">{name}</td>
          </tr>
          <tr>
            <td style="color: #64748b; font-weight: 600; border-bottom: 1px solid rgba(255,255,255,0.05);">Email Address:</td>
            <td style="color: #00e5ff; border-bottom: 1px solid rgba(255,255,255,0.05);"><a href="mailto:{visitor_email}" style="color: #00e5ff; text-decoration: none;">{visitor_email}</a></td>
          </tr>
          <tr>
            <td style="color: #64748b; font-weight: 600; border-bottom: 1px solid rgba(255,255,255,0.05);">Mobile Number:</td>
            <td style="color: #f1f5f9; border-bottom: 1px solid rgba(255,255,255,0.05);">{mobile}</td>
          </tr>
          <tr>
            <td style="color: #64748b; font-weight: 600; border-bottom: 1px solid rgba(255,255,255,0.05);">Reason for Contact:</td>
            <td style="color: #f59e0b; font-weight: 600; border-bottom: 1px solid rgba(255,255,255,0.05);">{reason}</td>
          </tr>
          <tr>
            <td style="color: #64748b; font-weight: 600;">Subject:</td>
            <td style="color: #f1f5f9; font-weight: 600;">{subject}</td>
          </tr>
        </table>

        <!-- Message Quote Box -->
        <div style="background: rgba(0, 229, 255, 0.04); border-left: 3px solid #00e5ff; padding: 16px 20px; border-radius: 4px; margin-bottom: 24px;">
          <h4 style="margin: 0 0 8px; font-size: 12px; color: #00e5ff; text-transform: uppercase; letter-spacing: 0.05em;">Message Body</h4>
          <p style="margin: 0; font-size: 14px; color: #e2e8f0; line-height: 1.6; white-space: pre-wrap;">{message_body}</p>
        </div>

        <!-- Action Button -->
        <table role="presentation" cellpadding="0" cellspacing="0" style="margin-top: 16px;">
          <tr>
            <td align="center" style="border-radius: 6px; background: #00e5ff;">
              <a href="mailto:{visitor_email}?subject=Re:%20{subject}" style="display: inline-block; padding: 12px 24px; font-size: 13px; font-weight: 700; color: #080c14; text-decoration: none; border-radius: 6px;">Reply to {name}</a>
            </td>
          </tr>
        </table>
      </td>
    </tr>

    <!-- Footer -->
    <tr>
      <td style="padding: 16px 32px; background: rgba(0, 0, 0, 0.4); border-top: 1px solid rgba(255, 255, 255, 0.08); font-size: 11px; color: #64748b;">
        <table width="100%">
          <tr>
            <td>Client IP: {ip_addr}</td>
            <td align="right">Platform Owner: {OWNER_NAME}</td>
          </tr>
        </table>
      </td>
    </tr>
  </table>
</body>
</html>
"""

    if not is_smtp_configured():
        logger.info(
            f"SMTP not configured (host or credentials missing). Simulated email delivery for inquiry #{inquiry_id} from {visitor_email}."
        )
        return {
            "success": False,
            "delivered": False,
            "smtp_accepted": False,
            "status": "simulated",
            "message": "SMTP credentials are not configured; no email was sent.",
            "mode": "simulated",
            "inquiry_id": inquiry_id
        }

    cfg = get_smtp_config()
    owner_dest_email = os.environ.get('OWNER_EMAIL', 'malikarshid01430@gmail.com')

    stage = "init"
    try:
        msg = MIMEMultipart('alternative')
        msg['Subject'] = f"[CarBot Inquiry] {reason}: {subject}"
        msg['From'] = f"CarBot Platform <{cfg['from_email']}>"
        msg['To'] = owner_dest_email
        msg['Reply-To'] = visitor_email

        part1 = MIMEText(text_content, 'plain', 'utf-8')
        part2 = MIMEText(html_content, 'html', 'utf-8')
        msg.attach(part1)
        msg.attach(part2)

        if cfg['port'] == 465:
            stage = "connecting"
            ctx = ssl.create_default_context()
            server = smtplib.SMTP_SSL(cfg['host'], cfg['port'], timeout=15, context=ctx)
            stage = "ehlo_initial"
            server.ehlo()
        else:
            stage = "connecting"
            server = smtplib.SMTP(cfg['host'], cfg['port'], timeout=15)
            stage = "ehlo_initial"
            server.ehlo()
            if cfg['secure']:
                stage = "starttls"
                ctx = ssl.create_default_context()
                server.starttls(context=ctx)
                stage = "ehlo_post_tls"
                server.ehlo()

        stage = "authentication"
        server.login(cfg['user'], cfg['password'])
        stage = "transmitting"
        server.sendmail(cfg['from_email'], [owner_dest_email], msg.as_string())
        stage = "quit"
        server.quit()
        stage = "completed"

        logger.info(f"Successfully transmitted contact inquiry email #{inquiry_id} to {owner_dest_email} (stage: completed).")
        return {
            "success": True,
            "delivered": True,
            "smtp_accepted": True,
            "status": "delivered",
            "message": f"Inquiry successfully delivered to {owner_dest_email}.",
            "mode": "smtp",
            "stage": "completed",
            "inquiry_id": inquiry_id
        }

    except smtplib.SMTPAuthenticationError as auth_err:
        sanitized = _sanitize_error_message(str(auth_err), cfg['password'])
        logger.error(f"SMTP error during '{stage}' stage on {cfg['host']}:{cfg['port']}. Verify SMTP_USERNAME and Google App Password. Details: {sanitized}")
        return {
            "success": False,
            "delivered": False,
            "smtp_accepted": False,
            "status": "failed",
            "error_type": "authentication_failure",
            "stage": stage,
            "message": "SMTP authentication failed. Please verify provider credentials.",
            "mode": "smtp",
            "inquiry_id": inquiry_id
        }
    except (smtplib.SMTPConnectError, ConnectionRefusedError) as conn_err:
        sanitized = _sanitize_error_message(str(conn_err), cfg['password'])
        logger.error(f"Cannot connect to SMTP server during '{stage}' stage ({cfg['host']}:{cfg['port']}). Details: {sanitized}")
        return {
            "success": False,
            "delivered": False,
            "smtp_accepted": False,
            "status": "failed",
            "error_type": "connection_failure",
            "stage": stage,
            "message": f"Unable to establish connection to SMTP host {cfg['host']}:{cfg['port']}.",
            "mode": "smtp",
            "inquiry_id": inquiry_id
        }
    except (socket.timeout, TimeoutError) as timeout_err:
        logger.error(f"SMTP transaction timed out during '{stage}' stage on {cfg['host']}:{cfg['port']}.")
        return {
            "success": False,
            "delivered": False,
            "smtp_accepted": False,
            "status": "failed",
            "error_type": "timeout",
            "stage": stage,
            "message": "SMTP server connection timed out.",
            "mode": "smtp",
            "inquiry_id": inquiry_id
        }
    except smtplib.SMTPServerDisconnected as disconn_err:
        sanitized = _sanitize_error_message(str(disconn_err), cfg['password'])
        is_auth_stage = (stage == "authentication")
        diag_msg = (
            "SMTP server disconnected during authentication. Gmail immediately closes connections when credentials or App Passwords are rejected (535 BadCredentials)."
            if is_auth_stage else
            "SMTP server disconnected unexpectedly during transaction."
        )
        logger.error(f"SMTP server {cfg['host']} disconnected during '{stage}' stage: {sanitized}. Diagnostic: {diag_msg}")
        return {
            "success": False,
            "delivered": False,
            "smtp_accepted": False,
            "status": "failed",
            "error_type": "authentication_failure" if is_auth_stage else "server_disconnected",
            "stage": stage,
            "message": diag_msg,
            "mode": "smtp",
            "inquiry_id": inquiry_id
        }
    except (smtplib.SMTPRecipientsRefused, smtplib.SMTPSenderRefused) as ref_err:
        sanitized = _sanitize_error_message(str(ref_err), cfg['password'])
        logger.error(f"SMTP address refused during '{stage}' stage: {sanitized}")
        return {
            "success": False,
            "delivered": False,
            "smtp_accepted": False,
            "status": "failed",
            "error_type": "address_refused",
            "stage": stage,
            "message": "Sender or recipient address was rejected by SMTP server.",
            "mode": "smtp",
            "inquiry_id": inquiry_id
        }
    except smtplib.SMTPException as smtp_err:
        sanitized = _sanitize_error_message(str(smtp_err), cfg['password'])
        logger.error(f"SMTP protocol error during '{stage}' stage ({cfg['host']}:{cfg['port']}): {sanitized}")
        return {
            "success": False,
            "delivered": False,
            "smtp_accepted": False,
            "status": "failed",
            "error_type": "smtp_protocol_error",
            "stage": stage,
            "message": f"SMTP protocol error: {sanitized}",
            "mode": "smtp",
            "inquiry_id": inquiry_id
        }
    except Exception as exc:
        sanitized = _sanitize_error_message(str(exc), cfg['password'])
        logger.error(f"Failed to dispatch email via SMTP during '{stage}' stage ({cfg['host']}:{cfg['port']}): {sanitized}")
        return {
            "success": False,
            "delivered": False,
            "smtp_accepted": False,
            "status": "failed",
            "error_type": "unexpected_error",
            "stage": stage,
            "message": f"SMTP transmission failed: {sanitized}",
            "mode": "smtp",
            "inquiry_id": inquiry_id
        }
