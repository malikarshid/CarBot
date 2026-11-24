# CarBot Deployment Guide
**Project:** CarBot, Smart Automotive Assistant
**Owner:** Arshid Ahmad Malik

This guide covers deploying CarBot to production environments, containers, and free cloud hosting platforms.

---

## 🚀 Recommended Deployment Options

### 1. Render (Web Service)
1. Push code to your GitHub repository.
2. Log in to [render.com](https://render.com) and click **New > Web Service**.
3. Select your repository.
4. Settings:
   - **Environment:** `Python 3`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
5. Set Environment Variables:
   - `SECRET_KEY`: `<generated_random_hex>`
   - `FLASK_ENV`: `production`
6. Click **Deploy Web Service**.

### 2. Railway
1. Go to [railway.app](https://railway.app) and click **New Project**.
2. Select **Deploy from GitHub repo**.
3. Railway automatically detects Python and runs with `gunicorn app:app`.
4. Configure variables: `SECRET_KEY`, `PORT` (Railway assigns automatically).

### 3. Docker Container
Build and run with Docker:
```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app"]
```
```bash
docker build -t carbot:latest .
docker run -p 5000:5000 -e SECRET_KEY="my_secret_key" carbot:latest
```

---

## 🔒 Production Security Checklist
- [x] Debug mode disabled (`FLASK_ENV=production`)
- [x] `SECRET_KEY` set to strong random string
- [x] Security headers active (`nosniff`, `SAMEORIGIN`)
- [x] Cookies set with `HttpOnly` and `SameSite=Lax`
- [x] No credentials or secrets committed to repository
- [x] Persistent database backed up regularly

&copy; 2025-2026 Arshid Ahmad Malik. All Rights Reserved.
