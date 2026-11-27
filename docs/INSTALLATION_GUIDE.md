# CarBot 2.4.0 — Installation & Deployment Guide

**Document Version:** 2.4.0  
**Status:** Stable Release  
**Platform Owner:** Arshid Ahmad Malik  

---

## 1. System Requirements

* **Operating System:** Windows 10/11, Ubuntu 20.04/22.04 LTS, Debian 12, or macOS 12+
* **Python Runtime:** Python 3.10, 3.11, 3.12, 3.13, or 3.14
* **Hardware:** Minimum 2 GB RAM, 1 CPU core, 500 MB disk storage
* **Network:** Outbound TCP access to port 587 (`smtp.gmail.com`) for email dispatch

---

## 2. Windows Installation (PowerShell)

### Step 1: Clone Repository
```powershell
git clone https://github.com/your-username/carbot-main.git
Set-Location -Path carbot-main
```

### Step 2: Create & Activate Virtual Environment
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### Step 3: Install Required Dependencies
```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Step 4: Configure Environment Files
```powershell
Copy-Item backend\.env.example backend\.env
```
Edit `backend/.env` with your preferred text editor (e.g., `notepad backend\.env`) and configure:
* `SECRET_KEY`: Set to a secure 32+ character string.
* `SMTP_USERNAME`: Your Gmail address (e.g. `malikarshid01430@gmail.com`).
* `SMTP_PASSWORD`: Your 16-character Google App Password.

### Step 5: Initialize SQLite Database
```powershell
python -c "import database; database.init_db(); print('Database initialized.')"
```

### Step 6: Start Application
```powershell
python app.py
```
Open **`http://127.0.0.1:5000`** in your browser.

---

## 3. Linux / macOS Installation (Bash)

```bash
# 1. Clone & enter repository
git clone https://github.com/your-username/carbot-main.git
cd carbot-main

# 2. Virtual environment setup
python3 -m venv venv
source venv/bin/activate

# 3. Dependencies
pip install --upgrade pip
pip install -r requirements.txt

# 4. Environment
cp backend/.env.example backend/.env
nano backend/.env

# 5. Database & Run
python3 -c "import database; database.init_db(); print('Database initialized.')"
python3 app.py
```

---

## 4. Production WSGI Deployment

### Windows (Waitress WSGI Server)
```powershell
pip install waitress
waitress-serve --listen=127.0.0.1:5000 app:app
```

### Linux (Gunicorn + Systemd)
```bash
gunicorn --workers 4 --bind 127.0.0.1:5000 --timeout 60 app:app
```

### Sample Nginx Reverse Proxy Configuration
```nginx
server {
    listen 80;
    server_name carbot.example.com;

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
    }
}
```
