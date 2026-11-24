# CarBot Environment Setup & Windows Configuration Guide

**Platform Owner:** Arshid Ahmad Malik  
**Version:** 2.2.0  

---

## 1. System Requirements

- **Operating System:** Windows 10/11, macOS, or Linux
- **Python:** Version 3.10, 3.11, 3.12, 3.13, or 3.14
- **Memory:** Minimum 2 GB RAM (4 GB recommended for WebGL 3D rendering)
- **Disk Space:** ~500 MB free space

---

## 2. Windows 11 Step-by-Step Installation

### Step 1: Open PowerShell
Open Windows PowerShell in the project directory:
```powershell
cd C:\Project\Carbot_Main
```

### Step 2: Create Virtual Environment
```powershell
python -m venv venv
```

### Step 3: Activate Virtual Environment
```powershell
.\venv\Scripts\Activate.ps1
```
*(If PowerShell restricts script execution, run: `Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned`)*

### Step 4: Install Dependencies
```powershell
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

### Step 5: Configure Environment Variables
Copy `.env.example` to `.env`:
```powershell
Copy-Item .env.example .env
```
Default configuration is pre-configured for instant local development.

### Step 6: Verify Database Initialization
```powershell
python -c "import database; database.init_db(); print('Database verified.')"
```

### Step 7: Run Automated Tests
```powershell
python -m pytest -v
```

### Step 8: Launch CarBot
```powershell
python run_app.py
```
Open your web browser and navigate to:
- Homepage: `http://127.0.0.1:5000/`
- Diagnostics Dashboard: `http://127.0.0.1:5000/dashboard`
- Parts Shop: `http://127.0.0.1:5000/product`
- Workshop Map: `http://127.0.0.1:5000/workshop`
- Performance Telemetry: `http://127.0.0.1:5000/performance`
