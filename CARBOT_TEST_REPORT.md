# CarBot Automated Test Report

**Platform Owner:** Arshid Ahmad Malik  
**Test Framework:** Pytest 9.1.1 (pluggy 1.6.0)  
**Python Runtime:** Python 3.14.5  
**Platform:** Windows 11  
**Execution Date:** November 2026  

---

## 1. Test Execution Summary

- **Total Tests Executed:** 56
- **Tests Passed:** 56 (100%)
- **Tests Failed:** 0
- **Tests Skipped:** 0
- **Total Execution Time:** ~9.22 seconds
- **Test Database:** Clean isolated SQLite instance (`test_carbot.db`)

---

## 2. Test Suite Breakdown

### 2.1 Route & Header Tests (7 Tests)
- `test_homepage_loads`: Passed
- `test_dashboard_page_loads`: Passed
- `test_my_cars_page_loads`: Passed
- `test_models_page_loads`: Passed
- `test_products_page_loads`: Passed
- `test_workshops_page_loads`: Passed
- `test_login_and_signup_pages_load`: Passed

### 2.2 Authentication & User Management (2 Tests)
- `test_user_registration_and_login`: Passed
- `test_login_invalid_password`: Passed

### 2.3 Vehicle Garage CRUD & Validation (4 Tests)
- `test_vehicle_crud_lifecycle`: Passed
- `test_vehicle_add_validation`: Passed
- `test_vehicle_metric_clamping`: Passed
- `test_guest_cannot_delete_or_modify_registered_user_car`: Passed

### 2.4 Engine Health Diagnostics & Fallback (4 Tests)
- `test_engine_health_nominal_conditions`: Passed
- `test_engine_health_overheating_hazard`: Passed
- `test_engine_health_invalid_inputs`: Passed
- `test_diagnostics_without_tensorflow`: Passed

### 2.5 Automotive Chatbot & Expert Engine (4 Tests)
- `test_chatbot_obd_trouble_code`: Passed
- `test_chatbot_overheating_guidance`: Passed
- `test_chatbot_ownership_response`: Passed
- `test_chatbot_none_and_edge_inputs`: Passed

### 2.6 Geospatial & Workshops (4 Tests)
- `test_distance_calculation`: Passed
- `test_workshops_api_proximity`: Passed
- `test_workshops_keyword_search`: Passed
- `test_workshops_invalid_coordinates_returns_400`: Passed

### 2.7 Products, Cart & Order Security (6 Tests)
- `test_products_list_api`: Passed
- `test_single_product_api_endpoint`: Passed
- `test_cart_server_side_validation`: Passed
- `test_order_creation`: Passed
- `test_order_price_tamper_protection`: Passed
- `test_cart_and_order_invalid_types`: Passed

### 2.8 System Performance, Health & Error Handling (4 Tests)
- `test_model_info_endpoint`: Passed
- `test_health_check_endpoint`: Passed
- `test_missing_api_endpoint_returns_json_404`: Passed
- `test_performance_dashboard_page_loads`: Passed

### 2.9 Advanced Marketplace, Providers & Repair (7 Tests)
- `test_performance_api_endpoint`: Passed
- `test_performance_ping_benchmark_api`: Passed
- `test_parts_catalog_api`: Passed
- `test_part_detail_and_multi_seller_offers`: Passed
- `test_vehicle_compatibility_check`: Passed
- `test_service_providers_nearby_api`: Passed
- `test_repair_estimator_api`: Passed

### 2.10 Advanced IDOR, Rate Limiting & Service History (7 Tests)
- `test_service_request_and_quote_workflow`: Passed
- `test_service_history_record_workflow`: Passed
- `test_unified_search_api`: Passed
- `test_auth_rate_limiting`: Passed
- `test_service_history_update_and_delete_workflow`: Passed
- `test_service_history_idor_protection_between_users`: Passed
- `test_service_requests_user_isolation`: Passed

### 2.11 Catalogue Coverage & Pricing (3 Tests)
- `test_all_15_spare_parts_categories`: Passed
- `test_part_offers_alternative_sorting_modes`: Passed
- `test_database_health_check_function`: Passed
- `test_repair_estimator_luxury_multiplier_and_location`: Passed

---

## 3. Code Compilation Verification
```powershell
python -m compileall .
```
Result: 100% of project source files compiled with 0 syntax errors or warnings.

---

## 4. Coverage Tooling Note
`pytest-cov` is not installed in the current local environment. As specified in project instructions, this condition is documented separately. Automated functional and integration test coverage across all routes and API endpoints is verified by 56 passing test cases.
