# CarBot Platform: Production Deployment Guide

**Owner & Platform Maintainer:** Arshid Ahmad Malik (`malikarshid01430@gmail.com`)  
**Profession:** Electronics and Communication (ECE) Engineer  
**Position:** Platform Owner & Lead Developer  
**Platform Version:** 2.3.0  
**Production Runtime:** Linux VPS / Docker / Cloud PaaS (Render, Heroku, Railway, AWS, DigitalOcean)  

---

## 1. Production Architecture Overview

In production, CarBot operates as a WSGI application powered by **Gunicorn** reverse-proxied behind **Nginx** or a Cloudflare edge proxy with SSL/TLS termination.

```mermaid
graph LR
    Browser["HTTPS Client"] --> Edge["Cloudflare / Nginx (SSL/TLS)"]
    Edge --> Gunicorn["Gunicorn WSGI (4 Workers)"]
    Gunicorn --> Flask["Flask Application (app.py)"]
    Flask --> SQLite["SQLite Database (carbot.db WAL Mode)"]
    Flask --> SMTP["SMTP Transactional Service"]
```

---

## 2. Pre-Deployment Verification Checklist

Before pushing to production or staging:
1. **Compilation Check:**
   ```powershell
   python -m compileall -q .
   ```
2. **Automated Test Suite:**
   ```powershell
   python -m pytest -v
   ```
   *(Ensure 64 of 64 tests pass with zero failures).*
3. **Environment Security:**
   - Ensure `.env` is NOT tracked in Git (`git status`).
   - Ensure `SECRET_KEY` is a cryptographically strong 64-character random string.
   - Set `SESSION_COOKIE_SECURE=true` once HTTPS is enabled.
   - Configure verified `EMAIL_HOST`, `EMAIL_USER`, and `EMAIL_PASSWORD`.

---

## 3. Deployment on Linux VPS (Ubuntu / Debian)

### Step 1: Clone Repository & Set Permissions
```bash
git clone <repository_url> /var/www/carbot
cd /var/www/carbot
```

### Step 2: Create Virtual Environment & Install Dependencies
```bash
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

### Step 3: Configure Environment File
```bash
cp .env.production.example .env
nano .env
```
Populate `SECRET_KEY`, `OWNER_EMAIL`, `OWNER_MOBILE`, and `EMAIL_PASSWORD`.

### Step 4: Systemd Service Configuration
Create `/etc/systemd/system/carbot.service`:
```ini
[Unit]
Description=CarBot Automotive Platform WSGI Service
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/var/www/carbot
Environment="PATH=/var/www/carbot/venv/bin"
ExecStart=/var/www/carbot/venv/bin/gunicorn --workers 4 --bind 127.0.0.1:5000 --timeout 60 app:app

Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
```

Enable and start the service:
```bash
sudo systemctl daemon-reload
sudo systemctl enable carbot
sudo systemctl start carbot
sudo systemctl status carbot
```

### Step 5: Nginx Reverse Proxy Configuration
Create `/etc/nginx/sites-available/carbot`:
```nginx
server {
    listen 80;
    server_name carbot.yourdomain.com;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location /static/ {
        alias /var/www/carbot/static/;
        expires 30d;
        add_header Cache-Control "public, no-transform";
    }
}
```

Enable site and install SSL with Certbot:
```bash
sudo ln -s /etc/nginx/sites-available/carbot /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx
sudo certbot --nginx -d carbot.yourdomain.com
```

---

## 4. Docker Deployment

### Dockerfile
```dockerfile
FROM python:3.11-slim

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

ENV FLASK_ENV=production
ENV HOST=0.0.0.0
ENV PORT=5000

CMD ["gunicorn", "--workers", "4", "--bind", "0.0.0.0:5000", "--timeout", "60", "app:app"]
```

### Docker Run Command
```bash
docker build -t carbot:2.3.0 .
docker run -d -p 5000:5000 --env-file .env --name carbot-container carbot:2.3.0
```

---

## 5. Disaster Recovery & Database Maintenance

- **Automated Nightly Backup Cron:**
  ```bash
  0 3 * * * cp /var/www/carbot/carbot.db /var/backups/carbot_$(date +\%F).db
  ```
- **Integrity Check:**
  ```bash
  sqlite3 /var/www/carbot/carbot.db "PRAGMA integrity_check;"
  ```
