# CarBot REST API Specification

**Platform Owner:** Arshid Ahmad Malik  
**Version:** 2.2.0  
**Base URL:** `http://127.0.0.1:5000`  

---

## 1. System & Health Endpoints

### `GET /api/health`
Returns system status, active database connectivity, and platform version.
- **Response:**
  ```json
  {
    "status": "healthy",
    "app": "CarBot",
    "version": "2.2.0",
    "owner": "Arshid Ahmad Malik",
    "database": "SQLite (Connected)",
    "diagnostics_ready": true
  }
  ```

### `GET /api/performance`
Returns live performance telemetry, endpoint latency percentiles, traffic metrics, and database statistics.

### `POST /api/performance/ping`
Executes latency benchmark against internal routes.

---

## 2. Authentication Endpoints

### `POST /api/auth/register`
Creates a new user account with hashed password.
- **Payload:** `{"username": "driver1", "email": "driver1@example.com", "password": "Password123!", "name": "Driver One"}`
- **Rate Limit:** 15 requests per minute per IP.

### `POST /api/auth/login`
Authenticates user and initiates session.
- **Payload:** `{"email": "driver1@example.com", "password": "Password123!"}`
- **Rate Limit:** 15 requests per minute per IP.

### `POST /api/auth/logout`
Clears session cookies.

### `GET /api/auth/me`
Retrieves currently logged-in user profile or `{ "authenticated": false, "user": null }`.

---

## 3. Vehicle Garage Endpoints

### `GET /api/cars`
Retrieves saved vehicles for the active session.

### `GET /api/cars/<id>`
Retrieves a single vehicle by ID with ownership check.

### `POST /api/cars`
Adds a vehicle with metric validation and bounds clamping.

### `PUT /api/cars/<id>`
Updates an existing vehicle owned by the user.

### `DELETE /api/cars/<id>`
Deletes a vehicle owned by the user.

---

## 4. Diagnostics & AI Endpoints

### `POST /api/predict-engine-health`
Evaluates engine health using neural network or calibrated physics heuristics.
- **Payload:** `{"mileage": 50000, "rpm": 2500, "temperature": 85, "oil_level": 90}`
- **Response:** Includes `status` (`Good`, `Warning`, `Danger`), `score`, `risk_level`, `factors`, `compound_risks`, `recommendations`.

### `POST /api/chatbot`
Processes automotive natural language queries and diagnostic codes.
- **Payload:** `{"message": "What causes P0300 misfire?"}`
- **Response:** `{"reply": "..."}`

---

## 5. Spare Parts & Multi-Seller Comparison

### `GET /api/parts`
Lists parts across 15 categories with optional search, category, and vehicle filters.

### `GET /api/parts/<id>`
Retrieves detailed part specifications and vehicle compatibility.

### `GET /api/parts/<id>/offers`
Evaluates multi-seller offers with itemized total cost (Price + Delivery + Tax) and smart sorting.

### `GET /api/vehicle-compatibility/check`
Verifies compatibility between part and vehicle parameters.

---

## 6. Service Providers & Geolocation

### `GET /api/providers`
Retrieves verified workshops across 19 categories with proximity sorting.

### `GET /api/providers/<id>`
Retrieves provider profile and services offered.

### `GET /api/geocode`
Forward geocodes address or city via OpenStreetMap Nominatim.

### `GET /api/reverse-geocode`
Reverse geocodes GPS coordinates to locality name.

---

## 7. Service History & Quotes

### `POST /api/service-requests`
Submits a workshop service quote inquiry (`REQ-XXXXXXXX`).

### `GET /api/service-requests`
Retrieves quote requests submitted by the active user.

### `POST /api/service-history`
Logs a verified maintenance record for a vehicle.

### `GET /api/service-history/<car_id>`
Retrieves maintenance logs for an authorized vehicle.

### `PUT /api/service-history/<record_id>`
Updates a maintenance log with ownership validation.

### `DELETE /api/service-history/<record_id>`
Deletes a maintenance log with ownership validation.
