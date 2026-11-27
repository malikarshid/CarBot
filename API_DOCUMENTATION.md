# CarBot Platform: REST API Documentation

**Owner & Platform Maintainer:** Arshid Ahmad Malik (`malikarshid01430@gmail.com`)  
**Profession:** Electronics and Communication (ECE) Engineer  
**Position:** Platform Owner & Lead Developer  
**Platform Version:** 2.3.0  
**Base URL:** `http://127.0.0.1:5000` (Local) / Custom Domain (Production)  
**Standard Response Format:** JSON (`application/json; charset=utf-8`)  

---

## 1. Authentication & Session Management

### 1.1 Register User
- **Endpoint:** `POST /api/auth/register`
- **Rate Limit:** 15 requests / 60 seconds
- **Request Body:**
  ```json
  {
    "name": "Arshid Ahmad Malik",
    "username": "arshid_m",
    "email": "arshid@example.com",
    "password": "StrongPassword123!"
  }
  ```
- **Response (201 Created):**
  ```json
  {
    "ok": true,
    "user": {
      "id": 1,
      "username": "arshid_m",
      "email": "arshid@example.com",
      "full_name": "Arshid Ahmad Malik"
    }
  }
  ```

### 1.2 Sign In
- **Endpoint:** `POST /api/auth/login`
- **Request Body:**
  ```json
  {
    "email": "arshid@example.com",
    "password": "StrongPassword123!"
  }
  ```
- **Response (200 OK):** Sets HTTP-only session cookie.

### 1.3 Current User Status
- **Endpoint:** `GET /api/auth/me`
- **Response (200 OK):**
  ```json
  {
    "authenticated": true,
    "user": {
      "id": 1,
      "email": "arshid@example.com",
      "full_name": "Arshid Ahmad Malik"
    }
  }
  ```

### 1.4 Sign Out
- **Endpoint:** `POST /api/auth/logout`
- **Response (200 OK):** Clears session cookie.

---

## 2. "Connect With the Owner" API

### 2.1 Get Public Owner Metadata
- **Endpoint:** `GET /api/owner-info`
- **Response (200 OK):**
  ```json
  {
    "ok": true,
    "owner_name": "Arshid Ahmad Malik",
    "owner_profession": "Electronics and Communication (ECE) Engineer",
    "owner_position": "Platform Owner & Lead Developer",
    "owner_email": "malikarshid01430@gmail.com",
    "owner_mobile": "+91-9682397579",
    "whatsapp_url": "https://wa.me/919682397579",
    "platform": "CarBot Smart Automotive Intelligence Platform",
    "title": "Platform Owner & Lead Developer",
    "version": "2.3.0"
  }
  ```

### 2.2 Get Contact Inquiry Categorized Reasons
- **Endpoint:** `GET /api/contact/reasons`
- **Response (200 OK):**
  ```json
  {
    "ok": true,
    "reasons": [
      "General Inquiry",
      "Business Collaboration",
      "Partnership Proposal",
      "Technical Support",
      "Project Discussion",
      "Feedback",
      "Feature Request",
      "Job Opportunity",
      "Other"
    ]
  }
  ```

### 2.3 Submit Contact Inquiry to Owner
- **Endpoint:** `POST /api/contact`
- **Rate Limit:** 5 requests / 10 minutes per IP
- **Security:** Honeypot field (`website_hp`)
- **Request Body:**
  ```json
  {
    "name": "Vikram Malhotra",
    "email": "vikram@example.com",
    "mobile": "+91-9876543210",
    "subject": "Platform Partnership",
    "reason": "Business Collaboration",
    "message": "Interested in evaluating CarBot for fleet telemetry integration."
  }
  ```
- **Response (201 Created):**
  ```json
  {
    "ok": true,
    "message": "Thank you, Vikram Malhotra! Your message has been transmitted directly to Arshid Ahmad Malik.",
    "inquiry_id": 4,
    "delivery_status": "delivered"
  }
  ```

---

## 3. Vehicle Garage Management

- `GET /api/cars`: List all vehicles for the authenticated user or active session.
- `POST /api/cars`: Add a new car (`make`, `model`, `year`, `mileage`, `engine`, `color`, `license_plate`).
- `PUT /api/cars/<id>`: Update vehicle specifications or baseline telemetry.
- `DELETE /api/cars/<id>`: Remove vehicle from garage (with strict IDOR ownership verification).

---

## 4. Digital Vehicle Service History

- `GET /api/service-history?car_id=<id>`: Retrieve maintenance logs for a vehicle.
- `POST /api/service-history`: Log new service record (`car_id`, `service_date`, `service_type`, `mileage`, `cost`, `workshop_name`, `notes`).
- `PUT /api/service-history/<id>`: Update existing maintenance record.
- `DELETE /api/service-history/<id>`: Remove service record (strictly owned by active user).

---

## 5. Engine Health Diagnostics

- **Endpoint:** `POST /api/predict-engine-health`
- **Request Body:**
  ```json
  {
    "mileage": 52000,
    "rpm": 2600,
    "temperature": 88,
    "oil_level": 92
  }
  ```
- **Response (200 OK):**
  ```json
  {
    "status": "Good",
    "score": 94.5,
    "source": "Calibrated Mechanical Heuristic Engine",
    "factors": {
      "rpm": "Nominal",
      "temp": "Normal",
      "oil": "Adequate",
      "mileage": "Standard"
    },
    "compound_risks": [],
    "message": "Engine vitals are optimal. All mechanical parameters are well within manufacturer tolerances."
  }
  ```

---

## 6. Spare Parts Catalog & Multi-Seller Comparison

- `GET /api/products`: Full catalog with category filtering (`?category=Braking`) and vehicle fitment check.
- `GET /api/products/<id>`: Product detail view including multi-seller offers and true payable cost breakdown.
- `POST /api/cart/validate`: Server-side recalculation of subtotal, tax, delivery fee, and total amount.
- `POST /api/orders`: Simulated checkout order creation with price-tamper protection.

---

## 7. Service Providers Directory & Geospatial Proximity

- `GET /api/workshops`: List workshops with category filtering (`?specialty=Braking`) and Haversine radius search (`?lat=19.076&lng=72.877&radius=10`).
- `GET /api/geocode?q=<search_text>`: OpenStreetMap Nominatim geocoding with 1-hour in-memory TTL caching.
- `POST /api/service-quotes`: Submit a service quote request to a verified workshop.

---

## 8. Platform Telemetry & System Health

- `GET /api/health`: Platform status, version (`2.2.0`), owner name, and database connectivity.
- `GET /api/performance`: Live server latency percentiles, status counts (2xx/3xx/4xx/5xx), and error rates.
- `POST /api/performance/ping`: High-resolution latency benchmark executing internal sub-millisecond pings.
