# CarBot 2.4.0 — Authenticated Email Delivery Architecture

**Document Version:** 2.4.0  
**Status:** Stable Release  
**Infrastructure Target:** Google Gmail SMTP (`smtp.gmail.com:587`)  
**Maintainer:** Arshid Ahmad Malik (Platform Owner & Lead Developer)  

---

## 1. Architectural Architecture & Principles

The CarBot email notification pipeline operates on a strict **Zero Message Loss** architecture:
1. **Persistence First:** Inbound contact submissions are committed to the SQLite `contact_inquiries` table *before* attempting network transmission.
2. **Decoupled Delivery Flag:** The database field `email_sent` is initialized to `0`. It is updated to `1` **only** upon receiving an explicit `250 2.0.0 OK` acceptance response from the SMTP server.
3. **Direct Reply-To:** Every generated email assigns `Reply-To: <visitor_email>`. When the owner replies in Gmail, the response is delivered directly to the visitor.
4. **Honest Frontend Feedback:** The client UI displays "Forwarded directly to owner" *strictly* when `email_delivered === true`. If the dispatch fails or is unconfigured, the UI honestly displays an amber notice confirming the message was stored in the platform database for manual review.

---

## 2. SMTP Protocol State Machine

```mermaid
stateDiagram-v2
    [*] --> Init: send_owner_contact_notification(payload)
    Init --> Connecting: socket.create_connection(smtp.gmail.com, 587)
    Connecting --> EHLO_Initial: server.ehlo() -> 250 OK
    EHLO_Initial --> StartTLS: server.starttls(context=ssl_context) -> 220 Ready
    StartTLS --> EHLO_PostTLS: server.ehlo() -> 250 OK (AUTH advertised)
    EHLO_PostTLS --> Authentication: server.login(user, app_password)
    
    Authentication --> Transmitting: 235 Accepted
    Authentication --> DisconnectTrap: 535 BadCredentials (Google drops socket)
    
    Transmitting --> Completed: 250 2.0.0 OK (Accepted for delivery)
    Transmitting --> ProtocolError: Refused / Timeout
    
    Completed --> [*]: Return {success: true, delivered: true, stage: 'completed'}
    DisconnectTrap --> [*]: Return {success: false, delivered: false, error_type: 'authentication_failure'}
    ProtocolError --> [*]: Return {success: false, delivered: false}
```

---

## 3. The `SMTPServerDisconnected` Root Cause & Resolution

### The Phenomenon
During initial testing with a dummy or unconfigured password, the client encountered:
```python
{'status': 'failed', 'error_type': 'server_disconnected', 'message': 'SMTP server disconnected unexpectedly during transaction.'}
```

### Protocol Analysis
Low-level SMTP debug tracing against `smtp.gmail.com:587` revealed:
1. TCP connection: `220 smtp.gmail.com at your service` (Success).
2. Initial `EHLO`: `250-smtp.gmail.com at your service` (Success).
3. `STARTTLS`: `220 2.0.0 Ready to start TLS` (Success).
4. Post-TLS `EHLO`: `250-AUTH LOGIN PLAIN XOAUTH2...` (Success).
5. `AUTH PLAIN`: Google returned `535-5.7.8 Username and Password not accepted`.
6. **Anti-Brute-Force Socket Teardown:** Immediately after returning `535`, Google's SMTP daemon abruptly terminated the TCP connection.
7. Python's `smtplib.login()` trapped the `535` internally and attempted an alternate auth scheme (`AUTH LOGIN`) on the terminated socket, causing Python to raise `SMTPServerDisconnected: Connection unexpectedly closed`.

### The Resolution
1. **Stage Tracking:** Added explicit stage tracking to `services/email_service.py`. When `SMTPServerDisconnected` occurs during the `authentication` stage, it is correctly diagnosed and reported as credential rejection.
2. **App Password Normalization:** Google generates App Passwords formatted with spaces (`xxxx xxxx xxxx xxxx`). `get_smtp_config()` automatically normalizes 16-character keys by removing internal spaces and trimming surrounding whitespace.
3. **Genuine App Password:** The owner configured an authentic Google App Password generated under their account's 2-Step Verification settings, resulting in immediate `235 2.7.0 Accepted` and `250 2.0.0 OK` responses.

---

## 4. Configuration Reference (`backend/.env`)

```dotenv
# Gmail SMTP Parameters
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USE_TLS=true
SMTP_USERNAME=malikarshid01430@gmail.com
SMTP_PASSWORD=your_16_letter_google_app_password
SMTP_FROM=malikarshid01430@gmail.com
OWNER_EMAIL=malikarshid01430@gmail.com
```

> [!CAUTION]
> Never use your personal Google account login password. Google strictly requires a **16-character Google App Password** generated via `https://myaccount.google.com/security` under 2-Step Verification.

---

## 5. Live SMTP Verification Procedure

To run a safe, controlled live SMTP probe:

```powershell
.\venv\Scripts\python.exe -c "
import services.email_service as es

probe = {
    'inquiry_id': 9999,
    'name': 'Live Probe Tester',
    'email': 'tester@example.com',
    'mobile': '+91-9876543210',
    'subject': 'Live SMTP Verification',
    'reason': 'Technical Support',
    'message': 'Validating live delivery to owner inbox.',
    'ip_address': '127.0.0.1'
}

result = es.send_owner_contact_notification(probe)
print('Live Result:', {k: v for k, v in result.items() if k != 'password'})
"
```

Expected Output:
```text
Live Result: {'success': True, 'delivered': True, 'smtp_accepted': True, 'status': 'delivered', 'message': 'Inquiry successfully delivered to malikarshid01430@gmail.com.', 'mode': 'smtp', 'stage': 'completed', 'inquiry_id': 9999}
```
