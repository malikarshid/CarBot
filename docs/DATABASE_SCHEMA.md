# CarBot 2.4.0 — Database Schema & Architecture

**Document Version:** 2.4.0  
**Status:** Stable Release  
**Database Engine:** SQLite 3 (Write-Ahead Logging Enabled)  
**Database File:** `carbot.db`  

---

## 1. Engine Configuration & Optimizations

CarBot initializes SQLite using production-grade resilience and concurrency pragmas:

```sql
PRAGMA journal_mode = WAL;         -- Write-Ahead Logging allows concurrent readers during writes
PRAGMA synchronous = NORMAL;       -- Fast transactions while preserving ACID guarantees
PRAGMA foreign_keys = ON;          -- Strict referential integrity enforcement
PRAGMA busy_timeout = 5000;        -- 5000ms wait threshold before SQLITE_BUSY to eliminate lock contention
```

---

## 2. Entity-Relationship Diagram

```mermaid
erDiagram
    USERS ||--o{ CARS : "owns (1:N)"
    USERS ||--o{ ORDERS : "places (1:N)"
    USERS ||--o{ SERVICE_REQUESTS : "creates (1:N)"
    USERS ||--o{ SERVICE_HISTORY : "records (1:N)"
    USERS ||--o{ USER_ACTIVITY : "triggers (1:N)"
    CARS ||--o{ SERVICE_HISTORY : "tracks (1:N)"
    PARTS ||--o{ PART_OFFERS : "aggregates (1:N)"
    SERVICE_PROVIDERS ||--o{ SERVICE_REQUESTS : "fulfills (1:N)"

    USERS {
        INTEGER id PK
        TEXT username UK
        TEXT email UK
        TEXT password_hash
        TEXT full_name
        TIMESTAMP created_at
    }

    CARS {
        INTEGER id PK
        INTEGER user_id FK
        TEXT make
        TEXT model
        INTEGER year
        INTEGER mileage
        TEXT engine
        TEXT color
        TEXT license_plate
        TEXT notes
        TEXT status
        INTEGER rpm
        INTEGER temperature
        INTEGER oil_level
        TIMESTAMP created_at
        TIMESTAMP updated_at
    }

    CONTACT_INQUIRIES {
        INTEGER id PK
        TEXT name
        TEXT email
        TEXT mobile
        TEXT subject
        TEXT reason
        TEXT message
        TEXT ip_address
        TEXT user_agent
        INTEGER email_sent
        TEXT status
        TIMESTAMP created_at
    }

    ORDERS {
        INTEGER id PK
        INTEGER user_id FK
        TEXT order_number UK
        REAL total_amount
        TEXT items_json
        TEXT status
        TEXT shipping_name
        TEXT shipping_address
        TIMESTAMP created_at
    }

    PARTS {
        TEXT id PK
        TEXT name
        TEXT category
        TEXT oem_number
        TEXT brand
        TEXT condition_type
        TEXT description
        REAL base_price
        REAL price_inr
        TEXT image_url
        TEXT warranty
        TEXT specs_json
        TEXT compatibility_json
        INTEGER in_stock
        TIMESTAMP created_at
    }

    PART_OFFERS {
        INTEGER id PK
        TEXT part_id FK
        TEXT seller_name
        TEXT seller_location
        REAL seller_rating
        INTEGER seller_reviews
        TEXT condition
        REAL price
        REAL price_inr
        REAL delivery_charge
        INTEGER delivery_days
        TEXT stock_status
        TEXT warranty
        TEXT return_policy
        TEXT source_type
        TEXT source_url
        TIMESTAMP last_verified
    }

    SERVICE_PROVIDERS {
        TEXT id PK
        TEXT name
        TEXT category
        TEXT provider_type
        TEXT address
        TEXT city
        TEXT pin_code
        REAL lat
        REAL lng
        TEXT phone
        TEXT website
        REAL rating
        INTEGER reviews_count
        TEXT rating_source
        TEXT hours
        TEXT specialties_json
        TEXT services_offered_json
        INTEGER verified
        TIMESTAMP last_checked
    }

    SERVICE_REQUESTS {
        INTEGER id PK
        TEXT request_number UK
        INTEGER user_id FK
        TEXT provider_id FK
        TEXT provider_name
        TEXT vehicle_info
        TEXT service_category
        TEXT problem_description
        TEXT preferred_date
        TEXT contact_name
        TEXT contact_phone
        TEXT contact_email
        TEXT status
        REAL estimated_cost
        TIMESTAMP created_at
    }

    SERVICE_HISTORY {
        INTEGER id PK
        INTEGER user_id FK
        INTEGER car_id FK
        TEXT service_date
        TEXT service_type
        INTEGER mileage
        REAL cost
        TEXT workshop_name
        TEXT notes
        TIMESTAMP created_at
    }

    USER_ACTIVITY {
        INTEGER id PK
        INTEGER user_id FK
        TEXT action
        TEXT details_json
        TEXT ip_address
        TIMESTAMP created_at
    }

    APP_SETTINGS {
        TEXT key PK
        TEXT value
        TEXT description
        TIMESTAMP updated_at
    }
```

---

## 3. Data Dictionary & Table Specifications

### 3.1 `contact_inquiries`
Records inbound visitor messages submitted through the Contact Owner portal.

| Column | Type | Constraints | Description |
|---|---|---|---|
| `id` | INTEGER | PRIMARY KEY AUTOINCREMENT | Unique sequence identifier |
| `name` | TEXT | NOT NULL | Visitor full name (2–100 chars) |
| `email` | TEXT | NOT NULL | Visitor contact email (Reply-To target) |
| `mobile` | TEXT | NOT NULL | Validated phone/mobile digits |
| `subject` | TEXT | NOT NULL | Inquiry subject line (2–150 chars) |
| `reason` | TEXT | NOT NULL | Categorical reason from approved directory |
| `message` | TEXT | NOT NULL | Detailed message body (10–3000 chars) |
| `ip_address`| TEXT | DEFAULT '127.0.0.1' | Client IPv4/IPv6 for rate-limiting |
| `user_agent`| TEXT | DEFAULT '' | Client browser user agent string |
| `email_sent`| INTEGER | DEFAULT 0 | 0 = Pending/Simulated/Failed, 1 = SMTP Accepted |
| `status` | TEXT | DEFAULT 'new' | Operational status (`new`, `reviewed`, `closed`) |
| `created_at`| TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Submission timestamp (UTC) |

### 3.2 `cars`
Stores vehicle profiles, technical attributes, and active live telemetry metrics.

| Column | Type | Description |
|---|---|---|
| `id` | INTEGER PK | Vehicle identifier |
| `user_id` | INTEGER FK | Owner user account ID (nullable for guest profiles) |
| `make` | TEXT | Manufacturer (e.g. Audi, BMW, Porsche) |
| `model` | TEXT | Model name (e.g. RS7, M5, 911 GT3) |
| `year` | INTEGER | Manufacturing year |
| `mileage` | INTEGER | Odometer reading in kilometers |
| `engine` | TEXT | Powertrain descriptor (e.g. 4.0L Twin-Turbo V8) |
| `rpm` | INTEGER | Live operating RPM telemetry |
| `temperature`| INTEGER | Coolant temperature in Celsius |
| `oil_level` | INTEGER | Engine oil level percentage (0–100%) |

---

## 4. Integrity Checks & Verification

To verify database consistency, execute:

```powershell
.\venv\Scripts\python.exe -c "
import sqlite3
con = sqlite3.connect('carbot.db')
cur = con.cursor()
cur.execute('PRAGMA integrity_check;')
print('Integrity Check:', cur.fetchall())
cur.execute('PRAGMA foreign_key_check;')
print('Foreign Key Violations:', cur.fetchall())
con.close()
"
```

Expected Output:
```text
Integrity Check: [('ok',)]
Foreign Key Violations: []
```
