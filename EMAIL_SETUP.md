# CarBot Platform: Email Notification Setup Guide

**Owner & Platform Maintainer:** Arshid Ahmad Malik (`malikarshid01430@gmail.com`)  
**Profession:** Electronics and Communication (ECE) Engineer  
**Position:** Platform Owner & Lead Developer  
**Platform Version:** 2.3.0  
**Service Location:** `services/email_service.py`  

---

## 1. Overview & Architecture

The CarBot transactional email service allows visitors, potential clients, and business partners to contact the platform owner directly via the **Connect With the Owner** interactive form.

```
Visitor Submits Form (index.html)
    │
    ▼
POST /api/contact (app.py)
    ├─► Rate Limiter Check (5 per 10 mins per IP)
    ├─► Honeypot Spam Verification (website_hp must be empty)
    ├─► Field Validation (Name, Email, Mobile, Subject, Reason, Message)
    │
    ├─► Save to SQLite Database (contact_inquiries table)
    │
    └─► services/email_service.py
         ├── Generates Plain-Text & Luxury HTML Email Templates
         ├── Sets Visitor's Email as Reply-To
         └── Connects to SMTP Provider (STARTTLS/SSL)
              ├─► Delivered to OWNER_EMAIL (Live Production)
              └─► Simulated & Logged (Development Mode)
```

---

## 2. Environment Variables Configuration

| Variable | Description | Example / Recommended Setting |
| :--- | :--- | :--- |
| `OWNER_NAME` | Name of the recipient platform owner. | `Arshid Ahmad Malik` |
| `OWNER_EMAIL` | Verified destination email where messages arrive. | `malikarshid01430@gmail.com` |
| `OWNER_MOBILE` | Owner phone / WhatsApp contact number. | `+91-9682397579` |
| `EMAIL_HOST` | SMTP server address. | `smtp.gmail.com` |
| `EMAIL_PORT` | Port for outgoing mail. | `587` (STARTTLS) or `465` (SSL) |
| `EMAIL_USER` | Authenticated username or email address. | `your_email@gmail.com` |
| `EMAIL_PASSWORD` | Authenticated SMTP password or App Password. | `xxxx xxxx xxxx xxxx` |
| `EMAIL_FROM` | Outgoing sender address. | `noreply@carbot.ai` |
| `EMAIL_SECURE` | Enforce STARTTLS on port 587. | `true` |

---

## 3. Provider Integration Guides

### Option A: Gmail SMTP (Standard for Low to Moderate Volume)
1. Log into your Google Account and navigate to **Security** $\rightarrow$ **2-Step Verification**.
2. At the bottom of the 2-Step Verification page, select **App Passwords**.
3. Create a new App Password named `CarBot Platform`.
4. Copy the generated 16-character code.
5. In your `.env` file, configure:
   ```ini
   EMAIL_HOST=smtp.gmail.com
   EMAIL_PORT=587
   EMAIL_USER=your_gmail_address@gmail.com
   EMAIL_PASSWORD=your_16_character_app_password
   EMAIL_FROM=your_gmail_address@gmail.com
   EMAIL_SECURE=true
   ```

### Option B: SendGrid / Brevo / Mailgun / AWS SES (High Volume / Production)
1. Create an API key with Mail Send permissions.
2. Configure your `.env` file:
   ```ini
   EMAIL_HOST=smtp.sendgrid.net
   EMAIL_PORT=587
   EMAIL_USER=apikey
   EMAIL_PASSWORD=your_sendgrid_api_key_here
   EMAIL_FROM=notifications@carbot.ai
   EMAIL_SECURE=true
   ```

### Option C: Simulated Development Mode (Default)
In development, if `EMAIL_HOST` is left blank, CarBot's email engine automatically switches to **Safe Simulation Mode**:
- Inbound inquiries are persisted in `contact_inquiries` table with complete metadata.
- Email contents are logged to server output.
- The visitor receives a professional confirmation receipt.
- No SMTP server connection is attempted, preventing development crashes or network timeouts.

---

## 4. Testing the Email Integration

To test the email notification service without running the web server:
```powershell
.\venv\Scripts\python -c "import services.email_service as es; print(es.send_owner_contact_notification({'inquiry_id': 1, 'name': 'Test User', 'email': 'test@example.com', 'mobile': '+91-9876543210', 'subject': 'Diagnostic Inquiry', 'reason': 'General Inquiry', 'message': 'Hello from test suite.'}))"
```
Output:
```json
{
  "success": true,
  "status": "simulated",
  "message": "Email delivery simulated successfully (SMTP host/credentials not configured for live sending).",
  "mode": "simulated",
  "inquiry_id": 1
}
```
All automated tests for email formatting and delivery are verified under `tests/test_contact_and_email.py`.
