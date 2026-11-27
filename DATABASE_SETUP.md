# CarBot Platform: Database Setup & Migration Guide

**Owner & Platform Maintainer:** Arshid Ahmad Malik (`malikarshid01430@gmail.com`)  
**Platform Version:** 2.2.0  
**Database Engine:** SQLite 3 (Standard Library `sqlite3`)  
**Default File Path:** `carbot.db` (Configurable via `DATABASE_PATH`)  

---

## 1. Database Architecture & Design Principles

CarBot uses an embedded SQLite 3 engine configured with:
- **Foreign Key Enforcement:** Enabled automatically on every connection (`PRAGMA foreign_keys = ON;`).
- **Connection Isolation:** Managed via Python `@contextmanager` in `database.py` with automatic rollback on unhandled exceptions and explicit commit upon completion.
- **Dictionary Row Factory:** Uses `sqlite3.Row` for fast key-based attribute access.
- **Safe Seeding & Non-Destructive Migrations:** All tables are created with `CREATE TABLE IF NOT EXISTS`. Seeding only inserts default demonstration records when tables are empty, ensuring existing user records are never overwritten.

---

## 2. Table Schemas & Relationships

### 2.1 `users` Table
Stores authenticated user credentials. Passwords are encrypted using Werkzeug's modern Scrypt/PBKDF2-SHA256 password hashing.
```sql
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    full_name TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### 2.2 `cars` Table
Vehicles saved in a user's digital garage with live OBD-II telemetry baseline parameters.
```sql
CREATE TABLE IF NOT EXISTS cars (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    make TEXT NOT NULL,
    model TEXT NOT NULL,
    year INTEGER NOT NULL,
    mileage INTEGER NOT NULL DEFAULT 50000,
    engine TEXT DEFAULT 'Petrol',
    color TEXT DEFAULT 'Silver',
    license_plate TEXT DEFAULT '',
    notes TEXT DEFAULT '',
    status TEXT DEFAULT 'Good',
    rpm INTEGER DEFAULT 2500,
    temperature INTEGER DEFAULT 85,
    oil_level INTEGER DEFAULT 90,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
```

### 2.3 `parts` Table (15 Automotive Categories)
Catalog of spare parts with OEM numbers, warranty, and compatibility matrices.
```sql
CREATE TABLE IF NOT EXISTS parts (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    category TEXT NOT NULL,
    oem_number TEXT,
    brand TEXT NOT NULL,
    condition_type TEXT DEFAULT 'New OEM',
    description TEXT,
    base_price REAL NOT NULL,
    price_inr REAL NOT NULL,
    image_url TEXT,
    warranty TEXT,
    specs_json TEXT,
    compatibility_json TEXT NOT NULL,
    in_stock INTEGER DEFAULT 1,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### 2.4 `part_offers` Table (Multi-Seller Price Comparison)
Enables transparent price comparison across verified distributors, local shops, and national distributors.
```sql
CREATE TABLE IF NOT EXISTS part_offers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    part_id TEXT NOT NULL,
    seller_name TEXT NOT NULL,
    seller_location TEXT NOT NULL,
    seller_rating REAL DEFAULT 4.5,
    seller_reviews INTEGER DEFAULT 50,
    condition TEXT NOT NULL,
    price REAL NOT NULL,
    price_inr REAL NOT NULL,
    delivery_charge REAL DEFAULT 0.0,
    delivery_days INTEGER DEFAULT 2,
    stock_status TEXT DEFAULT 'In Stock',
    warranty TEXT,
    return_policy TEXT,
    source_type TEXT DEFAULT 'Verified Distributor',
    source_url TEXT,
    last_verified TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (part_id) REFERENCES parts(id) ON DELETE CASCADE
);
```

### 2.5 `service_providers` Table (19 Workshop Categories)
Geocoded workshops and roadside emergency assistance centers.
```sql
CREATE TABLE IF NOT EXISTS service_providers (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    category TEXT NOT NULL,
    provider_type TEXT NOT NULL,
    address TEXT NOT NULL,
    city TEXT NOT NULL,
    pin_code TEXT,
    lat REAL NOT NULL,
    lng REAL NOT NULL,
    phone TEXT,
    website TEXT,
    rating REAL DEFAULT 4.8,
    reviews_count INTEGER DEFAULT 100,
    rating_source TEXT,
    hours TEXT,
    specialties_json TEXT,
    services_offered_json TEXT,
    verified INTEGER DEFAULT 1,
    last_checked TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### 2.6 `service_history` Table
Digital vehicle service logbook tracking dates, odometer readings, invoices, and workshops.
```sql
CREATE TABLE IF NOT EXISTS service_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    car_id INTEGER NOT NULL,
    service_date TEXT NOT NULL,
    service_type TEXT NOT NULL,
    mileage INTEGER NOT NULL,
    cost REAL NOT NULL,
    workshop_name TEXT NOT NULL,
    notes TEXT DEFAULT '',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (car_id) REFERENCES cars(id) ON DELETE CASCADE
);
```

### 2.7 `contact_inquiries` Table (Owner Inbound Messages)
Stores messages submitted through the Connect With the Owner form.
```sql
CREATE TABLE IF NOT EXISTS contact_inquiries (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL,
    mobile TEXT NOT NULL,
    subject TEXT NOT NULL,
    reason TEXT NOT NULL,
    message TEXT NOT NULL,
    ip_address TEXT,
    user_agent TEXT,
    email_sent INTEGER DEFAULT 0,
    status TEXT DEFAULT 'New',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### 2.8 `user_activity` Table (Audit Trail)
```sql
CREATE TABLE IF NOT EXISTS user_activity (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    action TEXT NOT NULL,
    details_json TEXT,
    ip_address TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL
);
```

### 2.9 `app_settings` Table
Key-value dynamic runtime configurations and feature flags.
```sql
CREATE TABLE IF NOT EXISTS app_settings (
    key TEXT PRIMARY KEY,
    value TEXT NOT NULL,
    description TEXT,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

---

## 3. Database Initialization & Backup Commands

### 3.1 Initializing the Database
The database is initialized automatically whenever `app.py` or `database.py` is imported:
```powershell
.\venv\Scripts\python -c "import database; print('Database successfully verified.')"
```

### 3.2 Creating Backups
To create an offline backup before executing manual administrative commands:
```powershell
Copy-Item carbot.db -Destination ("backups\carbot_manual_backup_" + (Get-Date -Format "yyyyMMdd_HHmmss") + ".db")
```

### 3.3 Inspecting Tables via Python
```powershell
.\venv\Scripts\python -c "import sqlite3; conn = sqlite3.connect('carbot.db'); cur = conn.cursor(); cur.execute('SELECT name FROM sqlite_master WHERE type=\"table\"'); print('Tables:', [r[0] for r in cur.fetchall()])"
```
