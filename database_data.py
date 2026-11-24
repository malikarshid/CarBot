"""
CarBot Comprehensive Automotive Marketplace & Service Ecosystem Seed Data
15 Spare Parts Categories (with Multi-Seller Offers) and 19 Service Provider Types.
Owner: Arshid Ahmad Malik
"""

# ==============================================================================
# 15 CATEGORIES OF CAR SPARE PARTS WITH MULTI-SELLER OFFERS & FITMENT
# ==============================================================================
SEED_PARTS = [
    # 1. Engine
    {
        "id": "part-eng-1",
        "name": "Iridium Power Laser Spark Plugs (Pack of 4)",
        "category": "Engine",
        "oem_number": "OEM-NGK-94460",
        "brand": "NGK Spark Plugs",
        "condition_type": "New OEM",
        "description": "0.6mm ultra-fine laser-welded iridium center electrode for maximum flame kernel expansion and fuel efficiency.",
        "base_price": 38.50,
        "price_inr": 3100,
        "image_url": "static/img/spark plug.jpeg",
        "warranty": "2 Years / 40,000 km",
        "specs": {"Thread": "14mm", "Hex": "16mm", "Gap": "1.1mm", "Heat Range": "6"},
        "compatibility": [
            {"make": "Honda", "models": ["Civic", "Accord", "CR-V", "City"], "years": [2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024], "engines": ["1.5L Turbo", "2.0L i-VTEC", "1.8L"]},
            {"make": "Toyota", "models": ["Corolla", "Camry", "RAV4", "Yaris"], "years": [2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023], "engines": ["1.8L Dual VVT-i", "2.0L Dynamic Force", "2.5L Hybrid"]},
            {"make": "Hyundai", "models": ["Elantra", "Sonata", "Tucson", "Creta"], "years": [2017, 2018, 2019, 2020, 2021, 2022], "engines": ["1.6L Gamma", "2.0L Nu"]}
        ],
        "offers": [
            {"seller_name": "AutoZone Direct", "seller_location": "Metropolis Distribution Center", "seller_rating": 4.9, "seller_reviews": 420, "condition": "New OEM", "price": 38.50, "price_inr": 3100, "delivery_charge": 0.0, "delivery_days": 1, "stock_status": "In Stock (48 units)", "warranty": "2 Years Factory Warranty", "return_policy": "30-Day Hassle-Free Return", "source_type": "Authorized OEM Distributor", "source_url": "https://autozone.com"},
            {"seller_name": "RockAuto Parts Depot", "seller_location": "Central Logistics Hub", "seller_rating": 4.7, "seller_reviews": 850, "condition": "New Genuine", "price": 34.20, "price_inr": 2750, "delivery_charge": 5.99, "delivery_days": 3, "stock_status": "In Stock (120 units)", "warranty": "1 Year Manufacturer Warranty", "return_policy": "30-Day Return (Buyer pays postage)", "source_type": "Direct Importer", "source_url": "https://rockauto.com"},
            {"seller_name": "NGK Official Flagship Store", "seller_location": "Regional Automotive Hub", "seller_rating": 5.0, "seller_reviews": 1200, "condition": "New OEM", "price": 41.00, "price_inr": 3300, "delivery_charge": 0.0, "delivery_days": 1, "stock_status": "In Stock (200+ units)", "warranty": "3 Years Guaranteed Fitment", "return_policy": "60-Day Return & Exchange", "source_type": "Brand Direct", "source_url": "https://ngkntk.com"},
            {"seller_name": "Boodmo Certified Spares", "seller_location": "Domestic Fast Warehouse", "seller_rating": 4.6, "seller_reviews": 310, "condition": "Tier-1 Aftermarket", "price": 29.90, "price_inr": 2400, "delivery_charge": 3.50, "delivery_days": 2, "stock_status": "In Stock (15 units)", "warranty": "6 Months Seller Warranty", "return_policy": "14-Day Return", "source_type": "Verified Marketplace Seller", "source_url": "https://boodmo.com"}
        ]
    },
    {
        "id": "part-eng-2",
        "name": "High-Flow Synthetic Engine Air Filter",
        "category": "Engine",
        "oem_number": "OEM-BOS-AF1742",
        "brand": "Bosch Automotive",
        "condition_type": "New OEM",
        "description": "Multi-layer micro-cellulose pleated filter media provides 99.3% filtration efficiency without restricting throttle response.",
        "base_price": 24.00,
        "price_inr": 1950,
        "image_url": "static/img/air filter.jpeg",
        "warranty": "1 Year / 20,000 km",
        "specs": {"Media": "Oiled Cotton Synthetic", "Efficiency": "99.3%", "Shape": "Panel Drop-in"},
        "compatibility": [
            {"make": "Honda", "models": ["Civic", "CR-V"], "years": [2016, 2017, 2018, 2019, 2020, 2021, 2022], "engines": ["1.5L Turbo", "2.0L"]},
            {"make": "Toyota", "models": ["Corolla", "Camry"], "years": [2018, 2019, 2020, 2021, 2022, 2023], "engines": ["1.8L", "2.5L"]},
            {"make": "Volkswagen", "models": ["Golf", "Jetta", "Passat"], "years": [2015, 2016, 2017, 2018, 2019, 2020], "engines": ["1.4L TSI", "2.0L TSI"]}
        ],
        "offers": [
            {"seller_name": "Bosch Official Store", "seller_location": "East Coast Terminal", "seller_rating": 4.9, "seller_reviews": 680, "condition": "New OEM", "price": 24.00, "price_inr": 1950, "delivery_charge": 0.0, "delivery_days": 1, "stock_status": "In Stock", "warranty": "1 Year OEM Warranty", "return_policy": "30 Days Free Return", "source_type": "Brand Direct", "source_url": "https://bosch-automotive.com"},
            {"seller_name": "EuroCarParts Wholesalers", "seller_location": "Industrial Sector 9", "seller_rating": 4.8, "seller_reviews": 920, "condition": "New Genuine", "price": 21.50, "price_inr": 1720, "delivery_charge": 4.00, "delivery_days": 2, "stock_status": "In Stock (32 units)", "warranty": "1 Year Warranty", "return_policy": "21 Days Return", "source_type": "Wholesale Distributor", "source_url": "https://eurocarparts.com"},
            {"seller_name": "K&N Performance Hub", "seller_location": "High-Speed Logistics Center", "seller_rating": 4.7, "seller_reviews": 340, "condition": "Tier-1 Aftermarket", "price": 19.99, "price_inr": 1600, "delivery_charge": 4.50, "delivery_days": 3, "stock_status": "In Stock", "warranty": "6 Months Warranty", "return_policy": "14 Days Return", "source_type": "Verified Retailer", "source_url": "https://knfilters.com"}
        ]
    },

    # 2. Braking
    {
        "id": "part-brk-1",
        "name": "Ceramic Disc Brake Pads Set (Front Axle)",
        "category": "Braking",
        "oem_number": "OEM-BRM-P83141",
        "brand": "Brembo Racing & OEM",
        "condition_type": "New OEM",
        "description": "Low-dust, noise-free ceramic friction formulation with stainless backing shims for fade-free stopping power.",
        "base_price": 54.00,
        "price_inr": 4350,
        "image_url": "static/img/break pad.jpeg",
        "warranty": "2 Years / 30,000 km",
        "specs": {"Compound": "Ceramic NAO", "Axle": "Front", "Thermal Max": "650°C", "Hardware": "Included"},
        "compatibility": [
            {"make": "Honda", "models": ["Civic", "Accord", "CR-V"], "years": [2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023], "engines": ["All Engines"]},
            {"make": "Toyota", "models": ["Corolla", "Camry", "RAV4"], "years": [2016, 2017, 2018, 2019, 2020, 2021, 2022], "engines": ["All Engines"]},
            {"make": "BMW", "models": ["3 Series (320i, 330i)", "4 Series"], "years": [2017, 2018, 2019, 2020, 2021, 2022], "engines": ["2.0L B48", "3.0L B58"]}
        ],
        "offers": [
            {"seller_name": "Brembo Official Store", "seller_location": "Brembo Direct Facility", "seller_rating": 5.0, "seller_reviews": 1100, "condition": "New OEM", "price": 54.00, "price_inr": 4350, "delivery_charge": 0.0, "delivery_days": 1, "stock_status": "In Stock (35 units)", "warranty": "2 Years Factory Warranty", "return_policy": "30 Days Free Return", "source_type": "Brand Direct", "source_url": "https://brembo.com"},
            {"seller_name": "Apex Performance Brakes", "seller_location": "Automotive Boulevard", "seller_rating": 4.8, "seller_reviews": 540, "condition": "New Genuine", "price": 49.50, "price_inr": 3990, "delivery_charge": 6.50, "delivery_days": 2, "stock_status": "In Stock (18 units)", "warranty": "1 Year Warranty", "return_policy": "30 Days Return", "source_type": "Authorized Supplier", "source_url": "https://apexparts.com"},
            {"seller_name": "Ferodo Fast Stops", "seller_location": "West Cargo Terminal", "seller_rating": 4.6, "seller_reviews": 290, "condition": "Tier-1 Aftermarket", "price": 42.00, "price_inr": 3390, "delivery_charge": 5.00, "delivery_days": 3, "stock_status": "In Stock", "warranty": "1 Year Warranty", "return_policy": "14 Days Return", "source_type": "Certified Retailer", "source_url": "https://ferodo.com"}
        ]
    },

    # 3. Suspension and steering
    {
        "id": "part-susp-1",
        "name": "Gas-Pressurized B4 OE Replacement Shock Absorber",
        "category": "Suspension and steering",
        "oem_number": "OEM-BIL-22-183644",
        "brand": "Bilstein Performance",
        "condition_type": "New OEM",
        "description": "Monotube gas-pressure damper engineered to restore factory handling composure, high-speed stability, and tire grip.",
        "base_price": 95.00,
        "price_inr": 7650,
        "image_url": "static/img/Engine Mount.jpeg",
        "warranty": "Limited Lifetime Warranty",
        "specs": {"Type": "Twin-Tube Gas Pressurized", "Position": "Front Axle", "Shaft": "Chrome Hardened"},
        "compatibility": [
            {"make": "BMW", "models": ["3 Series", "5 Series"], "years": [2015, 2016, 2017, 2018, 2019, 2020, 2021], "engines": ["All Engines"]},
            {"make": "Volkswagen", "models": ["Golf", "GTI", "Passat"], "years": [2015, 2016, 2017, 2018, 2019, 2020], "engines": ["All Engines"]},
            {"make": "Honda", "models": ["Civic", "Accord"], "years": [2017, 2018, 2019, 2020, 2021, 2022], "engines": ["All Engines"]}
        ],
        "offers": [
            {"seller_name": "Bilstein Official Hub", "seller_location": "Bavarian Parts Express", "seller_rating": 4.9, "seller_reviews": 780, "condition": "New OEM", "price": 95.00, "price_inr": 7650, "delivery_charge": 0.0, "delivery_days": 2, "stock_status": "In Stock (12 units)", "warranty": "Lifetime Limited Warranty", "return_policy": "30 Days Return", "source_type": "Brand Direct", "source_url": "https://bilstein.com"},
            {"seller_name": "SuspensionPros Depot", "seller_location": "Midwest Auto Center", "seller_rating": 4.7, "seller_reviews": 410, "condition": "New Genuine", "price": 88.00, "price_inr": 7100, "delivery_charge": 9.00, "delivery_days": 3, "stock_status": "In Stock (8 units)", "warranty": "2 Years Warranty", "return_policy": "30 Days Return", "source_type": "Wholesale Distributor", "source_url": "https://suspensionpros.com"},
            {"seller_name": "Monroe Ride Control", "seller_location": "Industrial Park West", "seller_rating": 4.6, "seller_reviews": 260, "condition": "Tier-1 Aftermarket", "price": 72.00, "price_inr": 5800, "delivery_charge": 8.00, "delivery_days": 4, "stock_status": "In Stock", "warranty": "1 Year Warranty", "return_policy": "14 Days Return", "source_type": "Certified Retailer", "source_url": "https://monroe.com"}
        ]
    },

    # 4. Electrical
    {
        "id": "part-elec-1",
        "name": "High-Capacity AGM 12V 70Ah 760CCA Car Battery",
        "category": "Electrical",
        "oem_number": "OEM-EXD-AGM70",
        "brand": "Exide Technologies",
        "condition_type": "New OEM",
        "description": "Absorbent Glass Mat technology delivers 4x the cyclic endurance of standard batteries. Built for Start-Stop and regenerative braking.",
        "base_price": 139.00,
        "price_inr": 11200,
        "image_url": "static/img/car bettery.jpeg",
        "warranty": "3 Years Free Replacement",
        "specs": {"Capacity": "70 Ah", "CCA": "760 Amps", "Terminal": "Standard Post", "Dimensions": "278x175x190mm"},
        "compatibility": [
            {"make": "BMW", "models": ["1 Series", "3 Series", "X3", "X5"], "years": [2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022], "engines": ["Petrol", "Diesel", "Mild Hybrid"]},
            {"make": "Mercedes-Benz", "models": ["C-Class", "E-Class", "GLC"], "years": [2015, 2016, 2017, 2018, 2019, 2020, 2021], "engines": ["All Engines"]},
            {"make": "Toyota", "models": ["Camry", "RAV4", "Fortuner"], "years": [2016, 2017, 2018, 2019, 2020, 2021, 2022], "engines": ["All Engines"]},
            {"make": "Tesla", "models": ["Model 3", "Model Y"], "years": [2018, 2019, 2020, 2021], "engines": ["Auxiliary 12V Battery"]}
        ],
        "offers": [
            {"seller_name": "BatteryExpress National", "seller_location": "Metropolitan Battery Hub", "seller_rating": 4.9, "seller_reviews": 1400, "condition": "New OEM", "price": 139.00, "price_inr": 11200, "delivery_charge": 0.0, "delivery_days": 1, "stock_status": "In Stock (30 units)", "warranty": "3 Years Full Replacement", "return_policy": "30 Days Return", "source_type": "Authorized Battery Network", "source_url": "https://batteryexpress.com"},
            {"seller_name": "PowerSource Auto Spares", "seller_location": "Southern Logistics Park", "seller_rating": 4.8, "seller_reviews": 620, "condition": "New Genuine", "price": 129.50, "price_inr": 10450, "delivery_charge": 12.00, "delivery_days": 2, "stock_status": "In Stock (15 units)", "warranty": "2 Years Warranty", "return_policy": "14 Days Return", "source_type": "Direct Distributor", "source_url": "https://powersource.com"},
            {"seller_name": "Bosch PowerMax Outlet", "seller_location": "Central Auto Yard", "seller_rating": 4.7, "seller_reviews": 890, "condition": "Tier-1 Aftermarket", "price": 119.00, "price_inr": 9600, "delivery_charge": 14.00, "delivery_days": 3, "stock_status": "In Stock (22 units)", "warranty": "2 Years Warranty", "return_policy": "14 Days Return", "source_type": "Certified Retailer", "source_url": "https://bosch-battery.com"}
        ]
    },

    # 5. Cooling
    {
        "id": "part-cool-1",
        "name": "Heavy-Duty Aluminum Radiator with Integrated Transmission Cooler",
        "category": "Cooling",
        "oem_number": "OEM-DEN-RAD4190",
        "brand": "Denso Thermal Systems",
        "condition_type": "New OEM",
        "description": "High-efficiency brazed aluminum core with anti-corrosion tank design for extreme thermal dissipation and engine longevity.",
        "base_price": 115.00,
        "price_inr": 9250,
        "image_url": "static/img/Coolant Temperature Sensor.jpeg",
        "warranty": "2 Years Unlimited Mileage",
        "specs": {"Core": "Brazed Aluminum", "Rows": "2 Row Core", "Trans Cooler": "Included", "Inlet/Outlet": "35mm"},
        "compatibility": [
            {"make": "Toyota", "models": ["Corolla", "Camry", "RAV4"], "years": [2014, 2015, 2016, 2017, 2018, 2019, 2020], "engines": ["1.8L", "2.0L", "2.5L"]},
            {"make": "Honda", "models": ["Civic", "CR-V"], "years": [2016, 2017, 2018, 2019, 2020, 2021], "engines": ["1.5L Turbo", "2.0L"]},
            {"make": "Hyundai", "models": ["Elantra", "Tucson"], "years": [2016, 2017, 2018, 2019, 2020], "engines": ["2.0L"]}
        ],
        "offers": [
            {"seller_name": "Denso Authorized Outlet", "seller_location": "Thermal Supply Central", "seller_rating": 4.9, "seller_reviews": 470, "condition": "New OEM", "price": 115.00, "price_inr": 9250, "delivery_charge": 0.0, "delivery_days": 2, "stock_status": "In Stock (9 units)", "warranty": "2 Years Manufacturer Warranty", "return_policy": "30 Days Return", "source_type": "Brand Direct", "source_url": "https://denso-thermal.com"},
            {"seller_name": "CoolingDirect Parts", "seller_location": "Airport Logistics Hub", "seller_rating": 4.7, "seller_reviews": 310, "condition": "New Genuine", "price": 105.00, "price_inr": 8450, "delivery_charge": 12.50, "delivery_days": 3, "stock_status": "In Stock (14 units)", "warranty": "1 Year Warranty", "return_policy": "30 Days Return", "source_type": "OEM Wholesaler", "source_url": "https://coolingdirect.com"}
        ]
    },

    # 6. Transmission and drivetrain
    {
        "id": "part-trans-1",
        "name": "Self-Adjusting Heavy-Duty Clutch Kit with Release Bearing",
        "category": "Transmission and drivetrain",
        "oem_number": "OEM-LUK-624318000",
        "brand": "LuK / Schaeffler Group",
        "condition_type": "New OEM",
        "description": "Complete clutch replacement kit including clutch disc, pressure plate, pilot bushing, and hydraulic release bearing.",
        "base_price": 185.00,
        "price_inr": 14900,
        "image_url": "static/img/Engine Mount.jpeg",
        "warranty": "2 Years / 50,000 km",
        "specs": {"Diameter": "240mm", "Splines": "23 Spline Hub", "Technology": "SAC Self-Adjusting"},
        "compatibility": [
            {"make": "Volkswagen", "models": ["Golf", "Polo", "Jetta", "Passat"], "years": [2014, 2015, 2016, 2017, 2018, 2019, 2020], "engines": ["1.4 TSI", "1.6 TDI", "2.0 TSI"]},
            {"make": "Honda", "models": ["Civic", "Accord"], "years": [2015, 2016, 2017, 2018, 2019], "engines": ["6-Speed Manual"]},
            {"make": "Toyota", "models": ["Corolla", "Yaris"], "years": [2014, 2015, 2016, 2017, 2018, 2019], "engines": ["Manual 5/6 Speed"]}
        ],
        "offers": [
            {"seller_name": "Schaeffler LuK Depot", "seller_location": "Drivetrain Hub West", "seller_rating": 4.9, "seller_reviews": 820, "condition": "New OEM", "price": 185.00, "price_inr": 14900, "delivery_charge": 0.0, "delivery_days": 2, "stock_status": "In Stock (11 kits)", "warranty": "2 Years Warranty", "return_policy": "30 Days Return", "source_type": "Brand Direct", "source_url": "https://schaeffler.com"},
            {"seller_name": "Driveline Direct Specialists", "seller_location": "Mid-Atlantic Depot", "seller_rating": 4.8, "seller_reviews": 460, "condition": "New Genuine", "price": 169.00, "price_inr": 13600, "delivery_charge": 15.00, "delivery_days": 3, "stock_status": "In Stock (7 kits)", "warranty": "1 Year Warranty", "return_policy": "21 Days Return", "source_type": "Wholesale Distributor", "source_url": "https://drivelinedirect.com"},
            {"seller_name": "Valeo Clutch Solutions", "seller_location": "Logistics City", "seller_rating": 4.6, "seller_reviews": 380, "condition": "Tier-1 Aftermarket", "price": 145.00, "price_inr": 11700, "delivery_charge": 14.00, "delivery_days": 4, "stock_status": "In Stock", "warranty": "1 Year Warranty", "return_policy": "14 Days Return", "source_type": "Verified Retailer", "source_url": "https://valeo.com"}
        ]
    },

    # 7. Fuel and air systems
    {
        "id": "part-fuel-1",
        "name": "High-Pressure Direct Injection Fuel Pump (HPFP)",
        "category": "Fuel and air systems",
        "oem_number": "OEM-DEL-HPFP882",
        "brand": "Delphi Technologies",
        "condition_type": "New OEM",
        "description": "Precision cam-driven high pressure fuel pump delivering up to 200 bar injection pressure for modern GDI/TSI engines.",
        "base_price": 220.00,
        "price_inr": 17800,
        "image_url": "static/img/Fuel Filter.jpeg",
        "warranty": "2 Years / 40,000 km",
        "specs": {"Pressure Max": "200 Bar", "Drive": "Camshaft Follower", "Fuel Type": "Gasoline Direct Injection"},
        "compatibility": [
            {"make": "Volkswagen", "models": ["Golf GTI", "Passat", "Tiguan"], "years": [2015, 2016, 2017, 2018, 2019, 2020, 2021], "engines": ["2.0L TSI / EA888"]},
            {"make": "Audi", "models": ["A3", "A4", "Q5"], "years": [2015, 2016, 2017, 2018, 2019, 2020], "engines": ["2.0L TFSI"]},
            {"make": "BMW", "models": ["320i", "330i", "X1"], "years": [2016, 2017, 2018, 2019, 2020], "engines": ["2.0L B48 Turbo"]}
        ],
        "offers": [
            {"seller_name": "Delphi Official Store", "seller_location": "Detroit Logistics Center", "seller_rating": 4.9, "seller_reviews": 610, "condition": "New OEM", "price": 220.00, "price_inr": 17800, "delivery_charge": 0.0, "delivery_days": 1, "stock_status": "In Stock (14 units)", "warranty": "2 Years OEM Warranty", "return_policy": "30 Days Free Return", "source_type": "Brand Direct", "source_url": "https://delphi.com"},
            {"seller_name": "German Auto Performance", "seller_location": "Euro Hub East", "seller_rating": 4.8, "seller_reviews": 390, "condition": "New Genuine", "price": 198.00, "price_inr": 16000, "delivery_charge": 12.00, "delivery_days": 2, "stock_status": "In Stock (6 units)", "warranty": "1 Year Warranty", "return_policy": "30 Days Return", "source_type": "Authorized Supplier", "source_url": "https://germanautoperf.com"},
            {"seller_name": "Bosch Remanufactured Direct", "seller_location": "Central Reman Facility", "seller_rating": 4.7, "seller_reviews": 520, "condition": "Refurbished A-Grade", "price": 155.00, "price_inr": 12500, "delivery_charge": 10.00, "delivery_days": 3, "stock_status": "In Stock (5 units)", "warranty": "1 Year Factory Refurbished Warranty", "return_policy": "30 Days Return", "source_type": "Factory Rebuilder", "source_url": "https://bosch-reman.com"}
        ]
    },

    # 8. HVAC
    {
        "id": "part-hvac-1",
        "name": "Automotive AC Compressor with Magnetic Clutch",
        "category": "HVAC",
        "oem_number": "OEM-VAL-AC7391",
        "brand": "Valeo Climate Control",
        "condition_type": "New OEM",
        "description": "Variable-displacement rotary AC compressor pre-filled with PAG 46 oil. Delivers ice-cold cabin cooling in high ambient temperatures.",
        "base_price": 265.00,
        "price_inr": 21400,
        "image_url": "static/img/Coolant Temperature Sensor.jpeg",
        "warranty": "2 Years Limited Warranty",
        "specs": {"Refrigerant": "R134a / R1234yf", "Oil": "PAG 46 (Pre-filled)", "Pulleys": "6-Groove Serpentine"},
        "compatibility": [
            {"make": "Honda", "models": ["Civic", "CR-V", "Accord"], "years": [2016, 2017, 2018, 2019, 2020, 2021], "engines": ["1.5L Turbo", "2.0L", "2.4L"]},
            {"make": "Toyota", "models": ["Corolla", "Camry", "RAV4"], "years": [2015, 2016, 2017, 2018, 2019, 2020], "engines": ["1.8L", "2.5L"]},
            {"make": "Hyundai", "models": ["Elantra", "Creta", "Tucson"], "years": [2016, 2017, 2018, 2019, 2020], "engines": ["All Engines"]}
        ],
        "offers": [
            {"seller_name": "Valeo Direct Outlet", "seller_location": "Climate Systems Center", "seller_rating": 4.9, "seller_reviews": 510, "condition": "New OEM", "price": 265.00, "price_inr": 21400, "delivery_charge": 0.0, "delivery_days": 2, "stock_status": "In Stock (8 units)", "warranty": "2 Years Warranty", "return_policy": "30 Days Free Return", "source_type": "Brand Direct", "source_url": "https://valeo.com"},
            {"seller_name": "AirCon Express Warehouse", "seller_location": "Metro South Yard", "seller_rating": 4.7, "seller_reviews": 320, "condition": "New Genuine", "price": 240.00, "price_inr": 19400, "delivery_charge": 16.00, "delivery_days": 3, "stock_status": "In Stock (12 units)", "warranty": "1 Year Warranty", "return_policy": "21 Days Return", "source_type": "HVAC Wholesaler", "source_url": "https://airconexpress.com"},
            {"seller_name": "Four Seasons Reman Depot", "seller_location": "West Air Center", "seller_rating": 4.5, "seller_reviews": 280, "condition": "Refurbished A-Grade", "price": 185.00, "price_inr": 14900, "delivery_charge": 14.00, "delivery_days": 4, "stock_status": "In Stock (4 units)", "warranty": "1 Year Warranty", "return_policy": "14 Days Return", "source_type": "Factory Rebuilder", "source_url": "https://4s.com"}
        ]
    },

    # 9. Body and exterior
    {
        "id": "part-body-1",
        "name": "Full LED Projector Headlamp Assembly (Passenger Right)",
        "category": "Body and exterior",
        "oem_number": "OEM-MAG-HL9021",
        "brand": "Marelli Automotive Lighting",
        "condition_type": "New OEM",
        "description": "DOT/SAE compliant crystal polycarbonate lens with dynamic LED turn signals, high-intensity projector beam, and integrated DRL.",
        "base_price": 210.00,
        "price_inr": 16900,
        "image_url": "static/img/spark plug.jpeg",
        "warranty": "2 Years Guarantee",
        "specs": {"Technology": "Bi-LED Projector", "Beam Pattern": "LHD / SAE Compliant", "Housing": "Polycarbonate"},
        "compatibility": [
            {"make": "Honda", "models": ["Civic"], "years": [2016, 2017, 2018, 2019, 2020, 2021], "engines": ["Sedan & Coupe"]},
            {"make": "Toyota", "models": ["Corolla"], "years": [2017, 2018, 2019, 2020], "engines": ["All Variants"]},
            {"make": "Hyundai", "models": ["Elantra"], "years": [2018, 2019, 2020], "engines": ["All Variants"]}
        ],
        "offers": [
            {"seller_name": "Marelli Lighting Store", "seller_location": "Exterior Optics Hub", "seller_rating": 4.9, "seller_reviews": 380, "condition": "New OEM", "price": 210.00, "price_inr": 16900, "delivery_charge": 0.0, "delivery_days": 2, "stock_status": "In Stock (7 units)", "warranty": "2 Years Warranty", "return_policy": "30 Days Free Return", "source_type": "Brand Direct", "source_url": "https://marelli.com"},
            {"seller_name": "AutoBodyParts Direct", "seller_location": "Collision Parts Depot", "seller_rating": 4.7, "seller_reviews": 720, "condition": "New Genuine", "price": 189.00, "price_inr": 15200, "delivery_charge": 15.00, "delivery_days": 3, "stock_status": "In Stock (16 units)", "warranty": "1 Year Warranty", "return_policy": "30 Days Return", "source_type": "Collision Wholesaler", "source_url": "https://autobodyparts.com"},
            {"seller_name": "LKQ Certified Recycled Parts", "seller_location": "Quality Salvage Center", "seller_rating": 4.6, "seller_reviews": 940, "condition": "Used A-Grade (No Scratches)", "price": 120.00, "price_inr": 9700, "delivery_charge": 18.00, "delivery_days": 4, "stock_status": "In Stock (2 units)", "warranty": "90 Days Replacement Warranty", "return_policy": "14 Days Return", "source_type": "Certified Recycler", "source_url": "https://lkqonline.com"}
        ]
    },

    # 10. Interior
    {
        "id": "part-int-1",
        "name": "Custom-Fit All-Weather Laser-Scanned Floor Liners",
        "category": "Interior",
        "oem_number": "OEM-WTH-FL412",
        "brand": "WeatherTech Custom Fit",
        "condition_type": "New OEM",
        "description": "High-density tri-extruded core with deep reservoir channels that trap mud, snow, water, and road debris away from your carpet.",
        "base_price": 89.00,
        "price_inr": 7200,
        "image_url": "static/img/air filter.jpeg",
        "warranty": "Lifetime Warranty",
        "specs": {"Material": "High-Density TPE", "Coverage": "Front & Rear Row", "Non-Slip": "Retention Clips Included"},
        "compatibility": [
            {"make": "Honda", "models": ["Civic", "Accord", "CR-V"], "years": [2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024], "engines": ["All Engines"]},
            {"make": "Toyota", "models": ["Corolla", "Camry", "RAV4"], "years": [2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023], "engines": ["All Engines"]},
            {"make": "Tesla", "models": ["Model 3", "Model Y"], "years": [2018, 2019, 2020, 2021, 2022, 2023, 2024], "engines": ["All Variants"]}
        ],
        "offers": [
            {"seller_name": "WeatherTech Official", "seller_location": "Custom Mold Plant", "seller_rating": 4.9, "seller_reviews": 1850, "condition": "New OEM", "price": 89.00, "price_inr": 7200, "delivery_charge": 0.0, "delivery_days": 2, "stock_status": "In Stock (45 sets)", "warranty": "Lifetime Warranty", "return_policy": "30 Days Free Return", "source_type": "Brand Direct", "source_url": "https://weathertech.com"},
            {"seller_name": "InteriorAuto Styles", "seller_location": "Midwest Cargo Hub", "seller_rating": 4.8, "seller_reviews": 410, "condition": "Tier-1 Aftermarket", "price": 69.50, "price_inr": 5600, "delivery_charge": 8.50, "delivery_days": 3, "stock_status": "In Stock (19 sets)", "warranty": "2 Years Warranty", "return_policy": "30 Days Return", "source_type": "Authorized Supplier", "source_url": "https://interiorautostyles.com"}
        ]
    },

    # 11. Tyres and wheels
    {
        "id": "part-tyre-1",
        "name": "Pilot Sport 4 All-Season Performance Tyre (225/45 R17 94W)",
        "category": "Tyres and wheels",
        "oem_number": "OEM-MCH-PS4-2254517",
        "brand": "Michelin Performance Tyres",
        "condition_type": "New OEM",
        "description": "Helio+ silica compound with dynamic response belt technology for crisp steering precision, wet braking grip, and 45,000-mile treadwear.",
        "base_price": 142.00,
        "price_inr": 11450,
        "image_url": "static/img/tyre.jpeg",
        "warranty": "45,000 Mile Manufacturer Treadwear",
        "specs": {"Size": "225/45 R17", "Load/Speed": "94W XL (168 mph)", "UTQG": "540 A A", "Season": "All-Season"},
        "compatibility": [
            {"make": "Honda", "models": ["Civic (Sport/Touring)", "Accord"], "years": [2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023], "engines": ["17-inch Wheels"]},
            {"make": "Toyota", "models": ["Corolla Hatchback", "Camry"], "years": [2017, 2018, 2019, 2020, 2021, 2022], "engines": ["17-inch Wheels"]},
            {"make": "BMW", "models": ["1 Series", "2 Series", "3 Series"], "years": [2014, 2015, 2016, 2017, 2018, 2019, 2020], "engines": ["17-inch Wheels"]},
            {"make": "Volkswagen", "models": ["Golf", "GTI", "Jetta"], "years": [2015, 2016, 2017, 2018, 2019, 2020, 2021], "engines": ["17-inch Wheels"]}
        ],
        "offers": [
            {"seller_name": "TireRack Express", "seller_location": "Tire Distribution Central", "seller_rating": 4.9, "seller_reviews": 3200, "condition": "New OEM", "price": 142.00, "price_inr": 11450, "delivery_charge": 0.0, "delivery_days": 1, "stock_status": "In Stock (64 tires)", "warranty": "45,000 Miles Treadlife", "return_policy": "30 Days Unmounted Return", "source_type": "Authorized Tire Distributor", "source_url": "https://tirerack.com"},
            {"seller_name": "DiscountTire Hub", "seller_location": "Regional Tire Depot", "seller_rating": 4.8, "seller_reviews": 2100, "condition": "New Genuine", "price": 134.50, "price_inr": 10850, "delivery_charge": 12.00, "delivery_days": 2, "stock_status": "In Stock (38 tires)", "warranty": "Standard Michelin Warranty", "return_policy": "30 Days Return", "source_type": "Direct Tire Retailer", "source_url": "https://discounttire.com"},
            {"seller_name": "Continental ExtremeContact Equivalent", "seller_location": "West Cargo Terminal", "seller_rating": 4.7, "seller_reviews": 890, "condition": "Tier-1 Aftermarket", "price": 118.00, "price_inr": 9500, "delivery_charge": 10.00, "delivery_days": 2, "stock_status": "In Stock (24 tires)", "warranty": "40,000 Miles Warranty", "return_policy": "14 Days Return", "source_type": "Verified Retailer", "source_url": "https://continental-tires.com"}
        ]
    },

    # 12. Exhaust and emissions
    {
        "id": "part-exh-1",
        "name": "Direct-Fit Stainless Catalytic Converter (EPA Compliant)",
        "category": "Exhaust and emissions",
        "oem_number": "OEM-MGN-CC4412",
        "brand": "MagnaFlow Emissions",
        "condition_type": "New OEM",
        "description": "Stainless steel tubular construction with high-grade washcoat wash-loading for maximum emissions reduction and CEL clearance.",
        "base_price": 240.00,
        "price_inr": 19400,
        "image_url": "static/img/Fuel Filter.jpeg",
        "warranty": "5 Years / 80,000 km EPA Compliant",
        "specs": {"Body": "409 Stainless Steel", "Substrate": "Ceramic Monolith", "Compliance": "Federal EPA Tier 2/3"},
        "compatibility": [
            {"make": "Honda", "models": ["Civic", "CR-V"], "years": [2015, 2016, 2017, 2018, 2019, 2020], "engines": ["1.5L Turbo", "2.0L", "2.4L"]},
            {"make": "Toyota", "models": ["Corolla", "Camry"], "years": [2014, 2015, 2016, 2017, 2018, 2019], "engines": ["1.8L", "2.5L"]},
            {"make": "Hyundai", "models": ["Elantra", "Sonata"], "years": [2015, 2016, 2017, 2018, 2019], "engines": ["2.0L", "2.4L"]}
        ],
        "offers": [
            {"seller_name": "MagnaFlow Direct", "seller_location": "Exhaust Systems Hub", "seller_rating": 4.9, "seller_reviews": 680, "condition": "New OEM", "price": 240.00, "price_inr": 19400, "delivery_charge": 0.0, "delivery_days": 2, "stock_status": "In Stock (12 units)", "warranty": "5 Years / 50k Miles", "return_policy": "30 Days Free Return", "source_type": "Brand Direct", "source_url": "https://magnaflow.com"},
            {"seller_name": "Walker Exhaust Pro", "seller_location": "Mid-Central Yard", "seller_rating": 4.7, "seller_reviews": 410, "condition": "Tier-1 Aftermarket", "price": 210.00, "price_inr": 16950, "delivery_charge": 18.00, "delivery_days": 3, "stock_status": "In Stock (7 units)", "warranty": "2 Years Warranty", "return_policy": "21 Days Return", "source_type": "Wholesale Distributor", "source_url": "https://walker.com"}
        ]
    },

    # 13. Lubricants and maintenance
    {
        "id": "part-lub-1",
        "name": "Mobil 1 Extended Performance Full Synthetic Motor Oil (5W-30, 5L)",
        "category": "Lubricants and maintenance",
        "oem_number": "OEM-MOB-5W30-5L",
        "brand": "Mobil 1 Advanced Synthetics",
        "condition_type": "New OEM",
        "description": "Full synthetic triple-action formula engineered for 20,000 miles between oil changes with unmatched sludge and deposit defense.",
        "base_price": 42.99,
        "price_inr": 3500,
        "image_url": "static/img/engine oil.jpeg",
        "warranty": "20,000 Miles Protection Guarantee",
        "specs": {"Viscosity": "5W-30", "Volume": "5 Liters", "Spec": "API SP, ILSAC GF-6A, dexos1 Gen3"},
        "compatibility": [
            {"make": "Universal", "models": ["All Modern Petrol, Hybrid & Light Diesel Engines"], "years": [2000, 2005, 2010, 2015, 2020, 2024], "engines": ["5W-30 Recommended Engines"]}
        ],
        "offers": [
            {"seller_name": "Walmart Auto Care", "seller_location": "National Fulfillment Center", "seller_rating": 4.9, "seller_reviews": 4500, "condition": "New Genuine", "price": 42.99, "price_inr": 3500, "delivery_charge": 0.0, "delivery_days": 1, "stock_status": "In Stock (150+ units)", "warranty": "Guaranteed Authentic", "return_policy": "90 Days Return", "source_type": "Authorized Mega Retailer", "source_url": "https://walmart.com"},
            {"seller_name": "Target Automotive Express", "seller_location": "Regional Hub South", "seller_rating": 4.8, "seller_reviews": 1100, "condition": "New Genuine", "price": 44.50, "price_inr": 3600, "delivery_charge": 0.0, "delivery_days": 1, "stock_status": "In Stock (85 units)", "warranty": "Manufacturer Authenticity", "return_policy": "30 Days Return", "source_type": "Retail Partner", "source_url": "https://target.com"},
            {"seller_name": "Castrol Edge 5W-30 Comparable", "seller_location": "Airport Logistics Hub", "seller_rating": 4.8, "seller_reviews": 2300, "condition": "Tier-1 Aftermarket", "price": 38.50, "price_inr": 3120, "delivery_charge": 4.50, "delivery_days": 2, "stock_status": "In Stock (90 units)", "warranty": "Full Synthetic Guarantee", "return_policy": "30 Days Return", "source_type": "Verified Retailer", "source_url": "https://castrol.com"}
        ]
    },

    # 14. Accessories
    {
        "id": "part-acc-1",
        "name": "4K Ultra-HD Dual Front & Rear Dashcam with GPS & Wi-Fi",
        "category": "Accessories",
        "oem_number": "OEM-VAN-N4PRO",
        "brand": "Vantrue Elite Systems",
        "condition_type": "New OEM",
        "description": "Sony STARVIS 2 night-vision sensors on front and rear cameras, voice control, 24/7 buffered parking mode, and supercapacitor.",
        "base_price": 149.00,
        "price_inr": 12100,
        "image_url": "static/img/OBD2 Bluetooth Scanner.jpeg",
        "warranty": "18 Months Warranty",
        "specs": {"Resolution": "4K Front + 1080p Rear", "Sensor": "Sony STARVIS 2", "Storage": "Supports up to 512GB", "Power": "Supercapacitor"},
        "compatibility": [
            {"make": "Universal", "models": ["All Vehicles (12V/24V Power Socket & Hardwire Compatible)"], "years": [1990, 2000, 2010, 2020, 2024], "engines": ["Universal Fit"]}
        ],
        "offers": [
            {"seller_name": "Vantrue Official Direct", "seller_location": "Electronics Port Center", "seller_rating": 4.9, "seller_reviews": 1450, "condition": "New OEM", "price": 149.00, "price_inr": 12100, "delivery_charge": 0.0, "delivery_days": 1, "stock_status": "In Stock (35 units)", "warranty": "18 Months Full Warranty", "return_policy": "30 Days Free Return", "source_type": "Brand Direct", "source_url": "https://vantrue.net"},
            {"seller_name": "BestBuy Automotive Tech", "seller_location": "Metro Tech Center", "seller_rating": 4.8, "seller_reviews": 980, "condition": "New Genuine", "price": 139.99, "price_inr": 11350, "delivery_charge": 5.99, "delivery_days": 2, "stock_status": "In Stock (18 units)", "warranty": "1 Year Warranty", "return_policy": "15 Days Return", "source_type": "Certified Retailer", "source_url": "https://bestbuy.com"}
        ]
    },

    # 15. EV components
    {
        "id": "part-ev-1",
        "name": "Type 2 to Type 1 32A Fast EV Charging Cable (5 Meters)",
        "category": "EV components",
        "oem_number": "OEM-MNK-EV32A5M",
        "brand": "Mennekes Electro-Mobility",
        "condition_type": "New OEM",
        "description": "IP65 weatherproof, silver-plated copper pins for 7.4kW single-phase fast charging at public charging stations and wallboxes.",
        "base_price": 119.00,
        "price_inr": 9650,
        "image_url": "static/img/OBD2 Bluetooth Scanner.jpeg",
        "warranty": "3 Years Guarantee",
        "specs": {"Rating": "32 Amp (7.4 kW)", "Connector": "Type 2 Mennekes", "Length": "5 Meters", "Rating IP": "IP65 Waterproof"},
        "compatibility": [
            {"make": "Tesla", "models": ["Model 3", "Model Y", "Model S", "Model X"], "years": [2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024], "engines": ["Type 2 Compatible"]},
            {"make": "Nissan", "models": ["Leaf"], "years": [2018, 2019, 2020, 2021, 2022, 2023], "engines": ["EV Powertrain"]},
            {"make": "Hyundai", "models": ["Ioniq 5", "Kona Electric"], "years": [2020, 2021, 2022, 2023, 2024], "engines": ["All Electric"]},
            {"make": "Kia", "models": ["EV6", "Niro EV"], "years": [2021, 2022, 2023, 2024], "engines": ["All Electric"]}
        ],
        "offers": [
            {"seller_name": "Mennekes EV Store", "seller_location": "EV Infrastructure Hub", "seller_rating": 4.9, "seller_reviews": 890, "condition": "New OEM", "price": 119.00, "price_inr": 9650, "delivery_charge": 0.0, "delivery_days": 2, "stock_status": "In Stock (26 units)", "warranty": "3 Years Warranty", "return_policy": "30 Days Free Return", "source_type": "Brand Direct", "source_url": "https://mennekes.com"},
            {"seller_name": "ChargePoint Pro Gear", "seller_location": "Green Mobility Yard", "seller_rating": 4.8, "seller_reviews": 420, "condition": "New Genuine", "price": 109.00, "price_inr": 8850, "delivery_charge": 8.00, "delivery_days": 3, "stock_status": "In Stock (14 units)", "warranty": "2 Years Warranty", "return_policy": "21 Days Return", "source_type": "Authorized EV Distributor", "source_url": "https://chargepoint.com"}
        ]
    }
]


# ==============================================================================
# 19 SERVICE PROVIDER CATEGORIES COVERED IN VERIFIED DIRECTORY
# ==============================================================================
SEED_PROVIDERS = [
    # 1. Independent Mechanics & Garages
    {
        "id": "ws-ind-1",
        "name": "Precision Auto Care & Master Mechanics",
        "category": "Independent Mechanics & Garages",
        "provider_type": "Independent Mechanic",
        "address": "184 Grand Avenue, Automotive Row",
        "city": "Metro City",
        "pin_code": "10001",
        "lat": 40.7306,
        "lng": -73.9352,
        "phone": "+1 (555) 782-4112",
        "website": "https://precisionautocare.example.com",
        "rating": 4.8,
        "reviews_count": 185,
        "rating_source": "Verified Customer Reviews (Google & CarBot)",
        "hours": "Mon-Fri: 7:30 AM - 6:30 PM, Sat: 8:00 AM - 4:00 PM",
        "specialties": ["General Maintenance", "Brake Overhauls", "Cooling Systems", "Suspension"],
        "services_offered": ["Oil Changes", "Brake Pad Replacement", "Safety Inspection", "Fluid Flush", "Tune-Ups"],
        "verified": True
    },

    # 2. Multi-Brand Workshops
    {
        "id": "ws-multi-1",
        "name": "Apex Motorsport & Multi-Brand Service Hub",
        "category": "Multi-Brand Workshops",
        "provider_type": "Multi-Brand Workshop",
        "address": "402 Industrial Parkway, Tech District",
        "city": "Metro City",
        "pin_code": "10002",
        "lat": 40.7128,
        "lng": -74.0060,
        "phone": "+1 (555) 342-8900",
        "website": "https://apexmotorsport.example.com",
        "rating": 4.9,
        "reviews_count": 240,
        "rating_source": "CarBot Certified Master Garage",
        "hours": "Mon-Sat: 8:00 AM - 7:00 PM",
        "specialties": ["Engine Diagnostics", "Dyno Tuning", "ECU Remapping", "Turbo Systems"],
        "services_offered": ["Full Engine Overhaul", "ECU Flashing", "Dyno Runs", "Suspension Upgrades", "Fleet Maintenance"],
        "verified": True
    },

    # 3. Authorized Brand Service Centers
    {
        "id": "ws-auth-1",
        "name": "Metro BMW & MINI Authorized Service Center",
        "category": "Authorized Brand Service Centers",
        "provider_type": "Authorized Brand Center",
        "address": "850 Boulevard of the Americas",
        "city": "Metro City",
        "pin_code": "10018",
        "lat": 40.7527,
        "lng": -73.9855,
        "phone": "+1 (555) 890-2000",
        "website": "https://metrobmwservice.example.com",
        "rating": 4.9,
        "reviews_count": 520,
        "rating_source": "Factory Authorized Dealer Network",
        "hours": "Mon-Fri: 7:00 AM - 7:00 PM, Sat: 8:00 AM - 5:00 PM",
        "specialties": ["BMW Factory Diagnostics (ISTA)", "OEM Warranty Work", "BMW M-Performance Calibration", "Recall Services"],
        "services_offered": ["BMW Condition Based Service (CBS)", "Software Programming", "OEM Component Replacement", "Complimentary Loaner Car"],
        "verified": True
    },

    # 4. Car Dealerships with Service Departments
    {
        "id": "ws-deal-1",
        "name": "Metro Toyota Flagship Dealership & Service Works",
        "category": "Car Dealerships with Service Departments",
        "provider_type": "Authorized Dealership Workshop",
        "address": "1200 Queens Expressway",
        "city": "Metro City",
        "pin_code": "11101",
        "lat": 40.7441,
        "lng": -73.9482,
        "phone": "+1 (555) 450-9900",
        "website": "https://metrotoyota.example.com",
        "rating": 4.8,
        "reviews_count": 680,
        "rating_source": "Verified Toyota Customer Index",
        "hours": "Mon-Sat: 7:00 AM - 6:30 PM",
        "specialties": ["Toyota Hybrid Synergy Drive", "Express Maintenance", "OEM Parts Counter", "Warranty Inspections"],
        "services_offered": ["ToyotaCare Complimentary Maintenance", "Brake Service", "Tire Rotation", "Recall Rectification"],
        "verified": True
    },

    # 5. Spare-Parts Wholesalers & Retailers
    {
        "id": "ws-parts-1",
        "name": "Continental Auto Spares & Wholesale Depot",
        "category": "Spare-Parts Wholesalers & Retailers",
        "provider_type": "Parts Wholesaler & Retail Store",
        "address": "55 Warehouse Way, Logistics Corridor",
        "city": "Metro City",
        "pin_code": "10014",
        "lat": 40.7380,
        "lng": -74.0040,
        "phone": "+1 (555) 321-7700",
        "website": "https://continentalparts.example.com",
        "rating": 4.8,
        "reviews_count": 310,
        "rating_source": "Wholesale Automotive Registry",
        "hours": "Mon-Sat: 7:30 AM - 6:00 PM",
        "specialties": ["OEM & Aftermarket Parts in Stock", "Trade Discounts", "Over-the-Counter Fitment Guidance", "Same-Day Delivery"],
        "services_offered": ["Parts Supply", "VIN Fitment Verification", "Battery Testing", "Special Orders for Imports"],
        "verified": True
    },

    # 6. OEM Parts Dealers
    {
        "id": "ws-oem-1",
        "name": "Genuine Honda & Acura OEM Parts Direct",
        "category": "OEM Parts Dealers",
        "provider_type": "OEM Parts Dealer",
        "address": "330 Commerce Boulevard",
        "city": "Metro City",
        "pin_code": "10022",
        "lat": 40.7600,
        "lng": -73.9680,
        "phone": "+1 (555) 670-4400",
        "website": "https://hondaoemdirect.example.com",
        "rating": 4.9,
        "reviews_count": 270,
        "rating_source": "Honda Genuine Parts Distribution",
        "hours": "Mon-Fri: 8:00 AM - 6:00 PM, Sat: 9:00 AM - 2:00 PM",
        "specialties": ["Factory Boxed Genuine Honda Spares", "Direct Factory Warranty", "VIN Match Guarantee"],
        "services_offered": ["Counter Sales", "Direct Shipping", "Mechanical Consultation"],
        "verified": True
    },

    # 7. Tyre & Wheel Service Centers
    {
        "id": "ws-tyre-1",
        "name": "SpeedyTire Wheel Alignment & Balancing Hub",
        "category": "Tyre & Wheel Service Centers",
        "provider_type": "Tyre & Wheel Specialist",
        "address": "90 Central Turnpike, Sector 4",
        "city": "Metro City",
        "pin_code": "10024",
        "lat": 40.7831,
        "lng": -73.9712,
        "phone": "+1 (555) 431-7722",
        "website": "https://speedytire.example.com",
        "rating": 4.7,
        "reviews_count": 420,
        "rating_source": "Google Local Reviews",
        "hours": "Open 7 Days: 7:00 AM - 9:00 PM",
        "specialties": ["Hunter 3D Laser Wheel Alignment", "Road Force Balancing", "Nitrogen Inflation", "TPMS Sensor Programming"],
        "services_offered": ["Tire Mount & Balance", "Puncture Repair", "Wheel Truing", "New Tires (Michelin, Pirelli, Bridgestone)"],
        "verified": True
    },

    # 8. Battery Shops & Roadside Battery Assistance
    {
        "id": "ws-bat-1",
        "name": "VoltMax 24/7 Mobile Battery & Jumpstart Express",
        "category": "Battery Shops & Roadside Battery Assistance",
        "provider_type": "Battery Specialist & Mobile Assist",
        "address": "210 Battery Row, Electric Plaza",
        "city": "Metro City",
        "pin_code": "10011",
        "lat": 40.7410,
        "lng": -73.9990,
        "phone": "+1 (555) 911-2288",
        "website": "https://voltmaxbattery.example.com",
        "rating": 4.9,
        "reviews_count": 590,
        "rating_source": "Emergency Roadside Assistance Network",
        "hours": "24/7 Rapid Response On-Call",
        "specialties": ["20-Minute Roadside Arrival", "AGM/EFB Batteries for Start-Stop", "Alternator & Parasitic Draw Testing", "Free Battery Recycling"],
        "services_offered": ["Mobile Battery Delivery & Fitment", "Jumpstart Assistance", "Alternator Test", "Warranty Replacements"],
        "verified": True
    },

    # 9. Car Electricians & Diagnostic Specialists
    {
        "id": "ws-elec-1",
        "name": "AutoLogic Electrical & ECU Diagnostic Labs",
        "category": "Car Electricians & Diagnostic Specialists",
        "provider_type": "Automotive Electrician",
        "address": "710 Electron Avenue, Tech Zone",
        "city": "Metro City",
        "pin_code": "10036",
        "lat": 40.7580,
        "lng": -73.9920,
        "phone": "+1 (555) 554-3210",
        "website": "https://autologicelec.example.com",
        "rating": 4.9,
        "reviews_count": 210,
        "rating_source": "ASE Master Certified Tech Registry",
        "hours": "Mon-Fri: 8:00 AM - 6:00 PM",
        "specialties": ["CAN Bus Wiring Troubleshooting", "ECU/BCM Short Circuit Repair", "Instrument Cluster Repair", "Immobilizer & Key Programming"],
        "services_offered": ["Full Computer Diagnostics", "Wiring Loom Restoration", "Starter & Alternator Overhaul", "Parasitic Drain Isolation"],
        "verified": True
    },

    # 10. AC & Climate Control Specialists
    {
        "id": "ws-ac-1",
        "name": "CoolBreeze Auto Air Conditioning & Climate Experts",
        "category": "AC & Climate Control Specialists",
        "provider_type": "AC Specialist",
        "address": "45 Frost Parkway, Chill Quarter",
        "city": "Metro City",
        "pin_code": "10016",
        "lat": 40.7480,
        "lng": -73.9780,
        "phone": "+1 (555) 222-3766",
        "website": "https://coolbreezeac.example.com",
        "rating": 4.8,
        "reviews_count": 195,
        "rating_source": "EPA Section 609 Certified Shop",
        "hours": "Mon-Sat: 8:00 AM - 6:30 PM",
        "specialties": ["R134a & R1234yf Nitrogen Leak Detection", "AC Compressor Overhaul", "Evaporator Replacement", "Anti-Bacterial Ozone Odor Treatment"],
        "services_offered": ["AC Gas Recharge", "Compressor Replacement", "Condenser De-clogging", "Cabin Filter Service"],
        "verified": True
    },

    # 11. Denting, Painting & Accident Bodywork
    {
        "id": "ws-body-1",
        "name": "MasterCraft Collision Center & Paintless Dent Repair (PDR)",
        "category": "Denting, Painting & Accident Bodywork",
        "provider_type": "Accident & Paint Workshop",
        "address": "1500 Bodywork Boulevard, Northside",
        "city": "Metro City",
        "pin_code": "10029",
        "lat": 40.7910,
        "lng": -73.9480,
        "phone": "+1 (555) 888-3368",
        "website": "https://mastercraftcollision.example.com",
        "rating": 4.9,
        "reviews_count": 340,
        "rating_source": "I-CAR Gold Class Certified",
        "hours": "Mon-Fri: 7:30 AM - 6:00 PM, Sat: 8:30 AM - 1:00 PM",
        "specialties": ["Paintless Dent Removal (PDR)", "Computerized Laser Chassis Alignment", "Down-Draft Heated Paint Booths", "OEM Color Match Matching"],
        "services_offered": ["Insurance Claims Assistance", "Panel Beating", "Ceramic Coating", "Bumper Repair & Plastic Welding"],
        "verified": True
    },

    # 12. Wheel Alignment, Balancing & Suspension
    {
        "id": "ws-susp-1",
        "name": "TrackLine Steering, Struts & Alignment Studio",
        "category": "Wheel Alignment, Balancing & Suspension",
        "provider_type": "Suspension Specialist",
        "address": "290 Suspension Way, Westside Hub",
        "city": "Metro City",
        "pin_code": "10019",
        "lat": 40.7650,
        "lng": -73.9910,
        "phone": "+1 (555) 774-8833",
        "website": "https://tracklinesuspension.example.com",
        "rating": 4.8,
        "reviews_count": 160,
        "rating_source": "Motorsport Engineering Registry",
        "hours": "Mon-Sat: 8:00 AM - 6:00 PM",
        "specialties": ["Coilover Tuning & Corner Balancing", "Strut & Shock Absorber Replacement", "Ball Joint & Control Arm Overhauls", "Power Steering Rack Repair"],
        "services_offered": ["4-Wheel Laser Alignment", "Bushing Replacement", "Steering Column Rebuild", "Ride Height Adjustment"],
        "verified": True
    },

    # 13. Engine, Transmission & Clutch Specialists
    {
        "id": "ws-trans-1",
        "name": "Heritage German Auto Werkstatt & Transmission Lab",
        "category": "Engine, Transmission & Clutch Specialists",
        "provider_type": "Powertrain Rebuilder",
        "address": "512 Highway 101, Westside Hub",
        "city": "Metro City",
        "pin_code": "10038",
        "lat": 40.6782,
        "lng": -73.9442,
        "phone": "+1 (555) 612-8876",
        "website": "https://heritagewerkstatt.example.com",
        "rating": 4.9,
        "reviews_count": 310,
        "rating_source": "ZF & Getrag Certified Rebuilders",
        "hours": "Mon-Fri: 8:00 AM - 6:00 PM",
        "specialties": ["ZF 6-Speed & 8-Speed Automatic Rebuilds", "Dual-Clutch DSG/PDK Repair", "Engine Timing Chain Replacement", "Cylinder Head Resurfacing"],
        "services_offered": ["Complete Transmission Rebuilding", "Manual Clutch Kit Fitment", "Valve Job", "Torque Converter Replacement"],
        "verified": True
    },

    # 14. Car Washing & Detailing Studios
    {
        "id": "ws-wash-1",
        "name": "GlossCraft Auto Spa & 9H Ceramic Coating Studio",
        "category": "Car Washing & Detailing Studios",
        "provider_type": "Detailing Studio",
        "address": "620 Shine Boulevard, South Waterfront",
        "city": "Metro City",
        "pin_code": "10004",
        "lat": 40.7040,
        "lng": -74.0120,
        "phone": "+1 (555) 344-9988",
        "website": "https://glosscraftspa.example.com",
        "rating": 5.0,
        "reviews_count": 480,
        "rating_source": "IDA International Detailing Association",
        "hours": "Open 7 Days: 8:00 AM - 7:30 PM",
        "specialties": ["Paint Correction (Multi-Stage Swirl Removal)", "Graphene & Ceramic Coating (5-Year)", "Interior Steam Sanitization & Leather Feed", "Paint Protection Film (PPF)"],
        "services_offered": ["Hand Wash", "Engine Bay Detailing", "Headlight Restoration", "Odor Elimination"],
        "verified": True
    },

    # 15. Puncture Repair & Mobile Tyre Vans
    {
        "id": "ws-punc-1",
        "name": "FlatFixer On-Demand Mobile Tyre & Puncture Van",
        "category": "Puncture Repair & Mobile Tyre Vans",
        "provider_type": "Mobile Tyre Van",
        "address": "Mobile Dispatch Fleet (Central Service Zone)",
        "city": "Metro City",
        "pin_code": "10003",
        "lat": 40.7280,
        "lng": -73.9900,
        "phone": "+1 (555) 247-8473",
        "website": "https://flatfixer.example.com",
        "rating": 4.9,
        "reviews_count": 390,
        "rating_source": "Roadside Emergency On-Demand Index",
        "hours": "24/7 Mobile Dispatch",
        "specialties": ["Mushroom Patch Radial Puncture Repair", "On-Location Tire Replacement", "Emergency Spare Wheel Mounting", "Valve Stem Replacement"],
        "services_offered": ["Roadside Puncture Plugging", "Mobile Wheel Balancing", "Emergency Tire Delivery"],
        "verified": True
    },

    # 16. 24/7 Towing, Breakdown & Roadside Assistance
    {
        "id": "ws-tow-1",
        "name": "Guardian Angel 24/7 Flatbed Towing & Heavy Recovery",
        "category": "24/7 Towing, Breakdown & Roadside Assistance",
        "provider_type": "Towing & Recovery Operator",
        "address": "88 Highway Access Road, Perimeter Hub",
        "city": "Metro City",
        "pin_code": "10007",
        "lat": 40.7150,
        "lng": -74.0100,
        "phone": "+1 (555) 762-8697",
        "website": "https://guardiantowing.example.com",
        "rating": 4.9,
        "reviews_count": 820,
        "rating_source": "State Towing Association Certified",
        "hours": "24 Hours / 365 Days Guaranteed Dispatch",
        "specialties": ["Zero-Degree Soft-Strap Flatbeds (Low Sports Cars & AWD)", "Underground Parking Garage Extraction", "Ditch & Winch Recovery", "Accident Scene Clearance"],
        "services_offered": ["Local & Long Distance Towing", "Accident Transport to Body Shop", "Emergency Fuel Delivery", "Lockout Assistance"],
        "verified": True
    },

    # 17. Vehicle Inspection & Pre-Purchase Certification
    {
        "id": "ws-insp-1",
        "name": "AutoVerify Comprehensive Pre-Purchase Inspection & Cert",
        "category": "Vehicle Inspection & Pre-Purchase Certification",
        "provider_type": "Independent Inspection Agency",
        "address": "415 Inspector Avenue, Registry Square",
        "city": "Metro City",
        "pin_code": "10013",
        "lat": 40.7200,
        "lng": -74.0020,
        "phone": "+1 (555) 987-1234",
        "website": "https://autoverifyinspections.example.com",
        "rating": 4.9,
        "reviews_count": 290,
        "rating_source": "National Vehicle Inspection Bureau",
        "hours": "Mon-Sat: 8:00 AM - 6:00 PM",
        "specialties": ["200-Point Pre-Purchase Mechanical Check", "Digital Paint Gauge Bodywork/Accident Detection", "ECU Mileage Tamper Scan", "Emission Compliance Verification"],
        "services_offered": ["Mobile Inspection at Seller Location", "Digital PDF Report with High-Res Photos", "Price Negotiation Advisory"],
        "verified": True
    },

    # 18. EV Service Centers & High-Voltage Specialists
    {
        "id": "ws-ev-1",
        "name": "VoltTech Hybrid & EV Specialist Garage",
        "category": "EV Service Centers & High-Voltage Specialists",
        "provider_type": "Certified EV & Hybrid Specialist",
        "address": "77 Green Boulevard, Energy Park",
        "city": "Metro City",
        "pin_code": "10036",
        "lat": 40.7589,
        "lng": -73.9851,
        "phone": "+1 (555) 902-3341",
        "website": "https://volttech.example.com",
        "rating": 5.0,
        "reviews_count": 140,
        "rating_source": "High-Voltage Electric Vehicle Tech Certified",
        "hours": "Mon-Sat: 8:30 AM - 6:00 PM",
        "specialties": ["High-Voltage Battery Cell Balancing & Repair", "Inverter & DC-DC Converter Troubleshooting", "EV Thermal Cooling Loop De-Aeration", "Tesla / Leaf / Ioniq Maintenance"],
        "services_offered": ["EV Battery Health Degradation Test", "Motor Bearing Lubrication", "High-Voltage Cable Insulation Test", "Brake Regeneration Calibration"],
        "verified": True
    },

    # 19. Exhaust & Emissions Test Centers
    {
        "id": "ws-exh-1",
        "name": "CleanAir State Certified Emissions & Muffler Overhaul",
        "category": "Exhaust & Emissions Test Centers",
        "provider_type": "Emissions Inspection Center",
        "address": "600 Cleanway Street, Sector 8",
        "city": "Metro City",
        "pin_code": "10025",
        "lat": 40.7980,
        "lng": -73.9650,
        "phone": "+1 (555) 441-9012",
        "website": "https://cleanairtest.example.com",
        "rating": 4.8,
        "reviews_count": 310,
        "rating_source": "Department of Environmental Conservation",
        "hours": "Mon-Fri: 7:30 AM - 6:30 PM, Sat: 8:00 AM - 3:00 PM",
        "specialties": ["Official State Smog & Emission Inspections", "OBD-II Readiness Monitor Reset & Drive Cycles", "Custom Stainless Exhaust Fabrication", "Catalytic Converter Theft Replacement"],
        "services_offered": ["Smog Check Certification", "Exhaust Leak Welding", "Muffler Replacement", "DPF Filter Regeneration"],
        "verified": True
    }
]
