# CarBot Production Deployment Guide

**Platform Owner:** Arshid Ahmad Malik  
**Version:** 2.2.0  
**Target Environments:** Render, Railway, Python VPS, Docker  

---

## 1. Production Architecture Overview

CarBot is structured as a WSGI-compliant Python application designed to run behind production application servers such as Gunicorn or uWSGI.

### 1.1 Storage Persistence Strategy
SQLite stores data in a single local file (`carbot.db`). On ephemeral hosting filesystems (e.g., standard container dynos without attached disks), SQLite files reset upon container restarts.
- **Recommended Cloud Deployment:** Use persistent disk storage (e.g., Render Persistent Disks or Railway Volumes attached at `/data` with `DATABASE_PATH=/data/carbot.db`).
- **PostgreSQL Migration Path:** For multi-instance horizontal scaling, the schema maps 1:1 to PostgreSQL using SQLAlchemy or standard psycopg3 adapters.

---

## 2. Platform Setup Instructions

### Option A: Render (Web Service)
1. Link your Git repository on Render.
2. Select **Python 3** environment.
3. Configure Build and Start commands:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app --workers 4 --bind 0.0.0.0:$PORT`
4. Set Environment Variables:
   - `SECRET_KEY`: `<secure_generated_hex_key>`
   - `FLASK_ENV`: `production`
   - `SESSION_COOKIE_SECURE`: `true`

### Option B: Railway
1. Create New Project -> Deploy from Git repo.
2. Railway detects Python and runs `gunicorn app:app` from the `Procfile`.
3. Add a persistent volume and mount it to persist SQLite data across deployments.

### Option C: Linux VPS (Ubuntu / Debian + Nginx + Gunicorn)
1. Install system prerequisites:
   ```bash
   sudo apt update && sudo apt install -y python3 python3-venv python3-pip nginx
   ```
2. Clone repository and set up virtual environment:
   ```bash
   cd /var/www/carbot
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
3. Configure Systemd service (`/etc/systemd/system/carbot.service`):
   ```ini
   [Unit]
   Description=CarBot WSGI Application
   After=network.target

   [Service]
   User=www-data
   WorkingDirectory=/var/www/carbot
   Environment="PATH=/var/www/carbot/venv/bin"
   Environment="FLASK_ENV=production"
   Environment="SECRET_KEY=generate_strong_key_here"
   ExecStart=/var/www/carbot/venv/bin/gunicorn --workers 4 --bind 127.0.0.1:5000 app:app

   [Install]
   WantedBy=multi-user.target
   ```
4. Configure Nginx reverse proxy with SSL (Let's Encrypt / Certbot).

---

## 3. Production Health Monitoring
- Ping endpoint: `GET /api/health`
- Live telemetry metrics: `GET /api/performance`
