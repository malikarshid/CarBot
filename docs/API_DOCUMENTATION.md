# CarBot 2.4.0 — REST API Specification & Reference

**Document Version:** 2.4.0  
**Status:** Stable Release  
**Base URL:** `http://127.0.0.1:5000`  
**Data Format:** JSON (`Content-Type: application/json`)  

---

## 1. Overview & Conventions

All endpoints return JSON objects. Standard HTTP status codes are employed across the platform:
* `200 OK`: Request succeeded.
* `201 Created`: Resource successfully created or inquiry saved.
* `400 Bad Request`: Validation failure, missing required fields, or malformed JSON.
* `401 Unauthorized`: Authentication required for protected endpoint.
* `403 Forbidden`: Cross-user resource modification attempt (IDOR protection).
* `404 Not Found`: Target resource or endpoint not found.
* `429 Too Many Requests`: Rate limit threshold exceeded.
* `500 Internal Server Error`: Server or database failure.

---

## 2. Core Platform Endpoints

### 2.1 Health Check
* **Endpoint:** `GET /api/health`
* **Auth:** None
* **Description:** Returns application status, database connectivity, and active version.
* **Response (200 OK):**
```json
{
  "app": "CarBot",
  "database": "SQLite (Connected)",
  "diagnostics_ready": true,
  "owner": "Arshid Ahmad Malik",
  "owner_profession": "Electronics and Communication (ECE) Engineer",
  "platform": "CarBot Smart Automotive Intelligence Platform",
  "status": "healthy",
  "version": "2.4.0"
}
```

### 2.2 Owner Profile Metadata
* **Endpoint:** `GET /api/owner-info`
* **Auth:** None
* **Description:** Public platform owner credentials and developer profile.
* **Response (200 OK):**
```json
{
  "ok": true,
  "owner_name": "Arshid Ahmad Malik",
  "owner_profession": "Electronics and Communication (ECE) Engineer",
  "owner_position": "Platform Owner & Lead Developer",
  "owner_email": "malikarshid01430@gmail.com",
  "owner_mobile": "+91-9682397579",
  "whatsapp_url": "https://wa.me/919682397579",
  "version": "2.4.0"
}
```

---

## 3. Contact & Inbound Inquiries

### 3.1 Contact Reasons Directory
* **Endpoint:** `GET /api/contact/reasons`
* **Auth:** None
* **Description:** Provides validated categorical reasons for contact.
* **Response (200 OK):**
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

### 3.2 Inbound Contact Submission
* **Endpoint:** `POST /api/contact`
* **Auth:** None (Protected by 5 req / 10 min IP rate limiter)
* **Headers:** `Content-Type: application/json`
* **Request Body:**
```json
{
  "name": "Alex Mercer",
  "email": "alex.mercer@prototype.example.com",
  "mobile": "+1-212-555-0199",
  "subject": "Platform Integration Discussion",
  "reason": "Business Collaboration",
  "message": "We would like to discuss integrating CarBot telemetry with our fleet management backend.",
  "website_hp": ""
}
```
* **Success Response (201 Created — Verified SMTP Delivery):**
```json
{
  "ok": true,
  "inquiry_id": 138,
  "email_delivered": true,
  "delivery_status": "delivered",
  "message": "Thank you, Alex Mercer! Your message has been saved and your notification was successfully forwarded directly to Arshid Ahmad Malik."
}
```
* **Fallback Response (201 Created — Saved in Database, Email Pending/Unconfigured):**
```json
{
  "ok": true,
  "inquiry_id": 139,
  "email_delivered": false,
  "delivery_status": "simulated",
  "message": "Thank you, Alex Mercer! Your message has been safely saved in the platform database, but the email notification could not be sent. Arshid Ahmad Malik will review your message directly from the platform."
}
```
* **Error Response (400 Bad Request):**
```json
{
  "ok": false,
  "error": "A valid email address is required (e.g. name@example.com)."
}
```

---

## 4. Authentication Endpoints

### 4.1 Register Account
* **Endpoint:** `POST /api/auth/register`
* **Request Body:**
```json
{
  "username": "driver_one",
  "email": "driver@example.com",
  "password": "SecurePassword123!",
  "full_name": "John Doe"
}
```
* **Response (201 Created):**
```json
{
  "ok": true,
  "message": "User registered successfully.",
  "user": { "id": 1, "username": "driver_one", "email": "driver@example.com" }
}
```

### 4.2 Login
* **Endpoint:** `POST /api/auth/login`
* **Request Body:**
```json
{
  "username": "driver_one",
  "password": "SecurePassword123!"
}
```
* **Response (200 OK):**
```json
{
  "ok": true,
  "message": "Login successful.",
  "user": { "id": 1, "username": "driver_one", "full_name": "John Doe" }
}
```

### 4.3 Get Current User Session
* **Endpoint:** `GET /api/auth/me`
* **Response (200 OK):**
```json
{
  "authenticated": true,
  "user": { "id": 1, "username": "driver_one", "full_name": "John Doe" }
}
```

### 4.4 Logout
* **Endpoint:** `POST /api/auth/logout`
* **Response (200 OK):**
```json
{
  "ok": true,
  "message": "Logged out successfully."
}
```

---

## 5. Vehicle Telemetry & Management

### 5.1 List Vehicles
* **Endpoint:** `GET /api/cars`
* **Response (200 OK):**
```json
{
  "cars": [
    {
      "id": 1,
      "make": "Audi",
      "model": "RS7 Sportback",
      "year": 2024,
      "mileage": 12500,
      "engine": "4.0L Twin-Turbo V8",
      "rpm": 2400,
      "temperature": 92,
      "oil_level": 88,
      "status": "Nominal"
    }
  ]
}
```

### 5.2 Add Vehicle
* **Endpoint:** `POST /api/cars`
* **Request Body:**
```json
{
  "make": "BMW",
  "model": "M5 Competition",
  "year": 2023,
  "mileage": 18000,
  "engine": "4.4L V8",
  "color": "Marina Bay Blue",
  "license_plate": "MH-01-AB-1234"
}
```
* **Response (201 Created):**
```json
{
  "success": true,
  "id": 2,
  "message": "Vehicle added successfully."
}
```

### 5.3 Update Vehicle
* **Endpoint:** `PUT /api/cars/<int:car_id>`
* **Response (200 OK):**
```json
{ "success": true, "message": "Vehicle updated successfully." }
```

### 5.4 Delete Vehicle
* **Endpoint:** `DELETE /api/cars/<int:car_id>`
* **Response (200 OK):**
```json
{ "success": true, "message": "Vehicle deleted successfully." }
```

---

## 6. Engine Diagnostics & Assistant

### 6.1 Predict Engine Health
* **Endpoint:** `POST /api/predict-engine-health`
* **Request Body:**
```json
{
  "rpm": 3200,
  "temperature": 98,
  "oil_level": 75
}
```
* **Response (200 OK):**
```json
{
  "health_score": 94.2,
  "status": "Good",
  "risk_level": "Low",
  "temperature_evaluation": "Nominal operating range (98°C)",
  "oil_evaluation": "Acceptable lubrication level",
  "recommendations": ["Perform next oil inspection in 3,500 km."]
}
```

### 6.2 Chatbot Automotive Assistant
* **Endpoint:** `POST /api/chatbot`
* **Request Body:**
```json
{
  "message": "My engine is running hot at 115 degrees C. What should I do?"
}
```
* **Response (200 OK):**
```json
{
  "reply": "CRITICAL ENGINE TEMPERATURE ALERT: 115°C indicates overheating. Safely pull over, turn off the engine immediately, and do not open the radiator cap until cool. Check coolant levels and inspect for radiator leaks once cooled."
}
```

---

## 7. Spare Parts Marketplace & Workshops

### 7.1 Search Parts Catalog
* **Endpoint:** `GET /api/parts?category=Braking&query=pad`
* **Response (200 OK):**
```json
{
  "parts": [
    {
      "id": "part-brk-1",
      "name": "Ceramic High-Performance Front Brake Pads",
      "category": "Braking",
      "brand": "Brembo",
      "base_price": 85.0,
      "price_inr": 7200.0,
      "in_stock": 1
    }
  ],
  "total": 1
}
```

### 7.2 Multi-Seller Offer Comparison
* **Endpoint:** `GET /api/parts/<part_id>/offers?sort=cheapest_total`
* **Response (200 OK):**
```json
{
  "part_id": "part-brk-1",
  "offers": [
    {
      "seller_name": "Apex Auto Components",
      "seller_location": "Mumbai",
      "seller_rating": 4.9,
      "condition": "OEM New",
      "price_inr": 7200.0,
      "delivery_charge": 150.0,
      "total_price_inr": 7350.0,
      "delivery_days": 2,
      "stock_status": "In Stock"
    }
  ]
}
```

### 7.3 Repair Cost Estimator
* **Endpoint:** `POST /api/repair-estimate`
* **Request Body:**
```json
{
  "job_id": "brake_pad_replacement",
  "luxury_brand": true,
  "location": "Tier 1"
}
```
* **Response (200 OK):**
```json
{
  "job_id": "brake_pad_replacement",
  "job_name": "Front & Rear Brake Pad Replacement",
  "base_hours": 2.5,
  "hourly_rate_inr": 1200,
  "estimated_cost_inr": 4500.0,
  "parts_estimate_inr": 8500.0,
  "total_estimate_inr": 13000.0
}
```
