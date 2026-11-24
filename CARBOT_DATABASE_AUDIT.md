# CarBot Database Audit & Schema Verification

**Platform Owner:** Arshid Ahmad Malik  
**Database Engine:** SQLite 3  
**Database File:** `carbot.db`  
**Version:** 2.2.0  

---

## 1. Tables Audit

### 1. `users`
- **Fields:** `id` (INTEGER PRIMARY KEY), `username` (TEXT UNIQUE), `email` (TEXT UNIQUE), `password_hash` (TEXT), `full_name` (TEXT), `created_at` (TIMESTAMP).
- **Security:** Passwords hashed using PBKDF2:SHA256 with random salt via Werkzeug. No plaintext passwords stored.

### 2. `cars`
- **Fields:** `id` (INTEGER PRIMARY KEY), `user_id` (INTEGER FK -> users.id), `make`, `model`, `year`, `mileage`, `engine`, `color`, `license_plate`, `notes`, `status`, `rpm`, `temperature`, `oil_level`, `created_at`, `updated_at`.
- **Integrity:** Foreign keys enforced (`ON DELETE CASCADE`). Physical values clamped to valid boundaries.

### 3. `parts`
- **Fields:** `id` (TEXT PRIMARY KEY), `name`, `category`, `oem_number`, `brand`, `condition_type`, `description`, `base_price`, `price_inr`, `image_url`, `warranty`, `specs_json`, `compatibility_json`, `in_stock`, `created_at`.
- **Integrity:** Covers 15 automotive categories. All image paths point to verified assets on disk.

### 4. `part_offers`
- **Fields:** `id` (INTEGER PRIMARY KEY), `part_id` (FK -> parts.id), `seller_name`, `seller_location`, `seller_rating`, `seller_reviews`, `condition`, `price`, `price_inr`, `delivery_charge`, `delivery_days`, `stock_status`, `warranty`, `return_policy`, `source_type`, `source_url`, `last_verified`.
- **Integrity:** Supports itemized calculation (Total = Price + Delivery + Tax). Foreign keys cascade on part deletion.

### 5. `service_providers`
- **Fields:** `id` (TEXT PRIMARY KEY), `name`, `category`, `provider_type`, `address`, `city`, `pin_code`, `lat`, `lng`, `phone`, `website`, `rating`, `reviews_count`, `rating_source`, `hours`, `specialties_json`, `services_offered_json`, `verified`, `last_checked`.
- **Integrity:** Covers 19 distinct automotive service specialties. Verified GPS coordinates for distance filtering.

### 6. `service_requests`
- **Fields:** `id` (INTEGER PRIMARY KEY), `request_number` (TEXT UNIQUE), `user_id` (FK -> users.id), `provider_id`, `provider_name`, `vehicle_info`, `service_category`, `problem_description`, `preferred_date`, `contact_name`, `contact_phone`, `contact_email`, `status`, `estimated_cost`, `created_at`.
- **Integrity:** Tracks service inquiries with unique `REQ-XXXXXXXX` tracking identifiers.

### 7. `service_history`
- **Fields:** `id` (INTEGER PRIMARY KEY), `user_id` (FK -> users.id), `car_id` (FK -> cars.id), `service_date`, `service_type`, `mileage`, `cost`, `workshop_name`, `notes`, `created_at`.
- **Integrity:** Authorized maintenance history per vehicle. Strict ownership isolation enforced via JOIN on `cars`.

### 8. `orders`
- **Fields:** `id` (INTEGER PRIMARY KEY), `user_id` (FK -> users.id), `order_number` (TEXT UNIQUE), `total_amount`, `items_json`, `status`, `shipping_name`, `shipping_address`, `created_at`.
- **Integrity:** Server-side price recalculation prevents client-side price tampering.

---

## 2. Connection Lifecycle & SQL Injection Defense
- Every query utilizes parameterized SQL bindings (`?`).
- Database connections use Python's `contextmanager` pattern ensuring immediate connection closure after execution.
- Foreign keys enabled globally on every connection via `PRAGMA foreign_keys = ON;`.
