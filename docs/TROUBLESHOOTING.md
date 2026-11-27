# CarBot 2.4.0 — Troubleshooting & Diagnostic Guide

**Document Version:** 2.4.0  
**Status:** Stable Release  
**Platform Owner:** Arshid Ahmad Malik  

---

## 1. Quick Diagnostic Decision Tree

```mermaid
flowchart TD
    Issue[Encountering an Issue?] --> Category{Issue Type}
    
    Category -->|Email Not Arriving| EmailCheck[Check SMTP_PASSWORD & Logs]
    Category -->|Server Won't Start| PortCheck[Check Port 5000 & Stale Processes]
    Category -->|Database Locked| DBCheck[Verify WAL Mode & Open Connections]
    Category -->|HTTP 429 Errors| RateCheck[Wait 10 minutes or check client IP]
    
    EmailCheck --> Sol1[Ensure 16-char App Password & 2-Step Verification]
    PortCheck --> Sol2[Run Stop-Process on orphaned python.exe instances]
    DBCheck --> Sol3[Ensure no external SQLite GUI is locking carbot.db]
    RateCheck --> Sol4[Sliding-window window resets automatically]
```

---

## 2. Common Issues & Solutions

### 2.1 SMTP Authentication Failure (`535 5.7.8 BadCredentials`)
* **Symptom:** Server log records: `SMTP error during 'authentication' stage on smtp.gmail.com:587. Details: (535, b'5.7.8 BadCredentials')`.
* **Root Cause:** Standard Google account password was entered instead of a 16-character Google App Password, or App Password was revoked.
* **Solution:**
  1. Navigate to **`https://myaccount.google.com/security`**.
  2. Confirm **2-Step Verification** is turned ON.
  3. Go to **App passwords** and generate a new password under the app name **`CarBot`**.
  4. Copy the 16-character code into `backend/.env` under `SMTP_PASSWORD`.
  5. Restart the server.

### 2.2 SMTPServerDisconnected: Connection unexpectedly closed
* **Symptom:** Direct test returns `error_type: server_disconnected`.
* **Root Cause:** Google's anti-brute-force defense abruptly terminates the TCP socket when authentication fails (response `535`), causing Python's `smtplib.login()` fallback to encounter a closed socket.
* **Solution:** Verify `SMTP_USERNAME` and `SMTP_PASSWORD` in `backend/.env`.

### 2.3 Contact Form Shows Amber Notice ("Inquiry Saved to Platform")
* **Symptom:** After submitting the contact form, the website displays an amber banner: *"✓ Inquiry Saved: ... email notification could not be sent."*
* **Explanation:** CarBot's decoupled persistence safely committed the message to SQLite (`contact_inquiries`), but SMTP credentials are either unconfigured or rejected by Gmail.
* **Solution:** Check the Flask console log. Confirm `backend/.env` exists and contains valid SMTP settings.

### 2.4 Port 5000 Already in Use (`OSError: [Errno 98] Address already in use`)
* **Symptom:** Flask fails to bind to `127.0.0.1:5000` on startup.
* **Root Cause:** A previous background Python process was left running.
* **Solution (Windows PowerShell):**
  ```powershell
  # Find and kill orphaned Python processes
  Get-Process python -ErrorAction SilentlyContinue | Stop-Process -Force
  
  # Restart CarBot
  python app.py
  ```

### 2.5 Database Locked (`sqlite3.OperationalError: database locked`)
* **Symptom:** HTTP 500 error on database operations.
* **Root Cause:** An external database viewer or backup utility has opened `carbot.db` with an exclusive lock.
* **Solution:** Close external SQLite GUI tools (e.g. DB Browser for SQLite). CarBot automatically operates in WAL mode (`PRAGMA journal_mode=WAL;`), which supports concurrent readers.

### 2.6 Rate Limit Exceeded (HTTP 429)
* **Symptom:** Submission returns: `{"ok": false, "error": "Rate limit exceeded. Please wait a few minutes..."}`.
* **Root Cause:** More than 5 contact submissions were made within a 10-minute window from the same client IP.
* **Solution:** Wait for the sliding window to clear (10 minutes) or restart the development server to flush in-memory rate limiters.
