"""
CarBot Product Catalog & Workshop Directory Data
Owner: Arshid Ahmad Malik
"""

import math
from typing import List, Dict, Any

PRODUCTS = [
    {
        "id": "prod-1",
        "name": "High-Flow Synthetic Engine Oil (5W-30, 5L)",
        "category": "Fluids & Filters",
        "price": 42.99,
        "price_inr": 3500,
        "rating": 4.9,
        "reviews": 128,
        "in_stock": True,
        "image": "static/img/engine oil.jpeg",
        "compatibility": "Compatible with 98% of modern Petrol & Hybrid engines",
        "description": "Full synthetic motor oil engineered for superior thermal stability, sludge resistance, and cold-start hydrodynamic protection.",
        "specs": {"Viscosity": "5W-30", "Volume": "5 Liters", "Standard": "API SP / ILSAC GF-6A"}
    },
    {
        "id": "prod-2",
        "name": "Iridium Power Spark Plugs (Set of 4)",
        "category": "Ignition & Electrical",
        "price": 34.50,
        "price_inr": 2800,
        "rating": 4.8,
        "reviews": 94,
        "in_stock": True,
        "image": "static/img/spark plug.jpeg",
        "compatibility": "Universal 14mm thread for 4-cylinder & 6-cylinder engines",
        "description": "Ultra-fine 0.6mm laser-welded iridium center electrode for maximum spark energy, efficient combustion, and throttle response.",
        "specs": {"Electrode": "Laser Iridium", "Hex Size": "16mm", "Gap": "0.044 in"}
    },
    {
        "id": "prod-3",
        "name": "Performance High-Flow Air Filter",
        "category": "Fluids & Filters",
        "price": 24.99,
        "price_inr": 1950,
        "rating": 4.7,
        "reviews": 76,
        "in_stock": True,
        "image": "static/img/air filter.jpeg",
        "compatibility": "Direct OEM drop-in replacement for standard airboxes",
        "description": "Multi-layer pleated micro-cotton media provides up to 40% more airflow while trapping 99% of particulate contaminants.",
        "specs": {"Media": "Oiled Cotton Gauze", "Reusable": "Yes (Washable)", "Efficiency": "99.2%"}
    },
    {
        "id": "prod-4",
        "name": "Ceramic Disc Brake Pads (Front Axle Set)",
        "category": "Brakes & Suspension",
        "price": 58.00,
        "price_inr": 4600,
        "rating": 4.9,
        "reviews": 115,
        "in_stock": True,
        "image": "static/img/break pad.jpeg",
        "compatibility": "Fits sedans, coupes, and compact SUVs (Front axle)",
        "description": "Low-dust, noise-free ceramic friction compound with multi-layer rubberized shims for fade-free stopping power.",
        "specs": {"Compound": "Advanced Ceramic", "Hardware": "Stainless Steel Clips Included", "Thermal Range": "0 - 550°C"}
    },
    {
        "id": "prod-5",
        "name": "High-Capacity AGM 12V Car Battery (60Ah, 680 CCA)",
        "category": "Ignition & Electrical",
        "price": 129.99,
        "price_inr": 8900,
        "rating": 4.8,
        "reviews": 63,
        "in_stock": True,
        "image": "static/img/car bettery.jpeg",
        "compatibility": "Compatible with Start-Stop vehicles and high electrical load systems",
        "description": "Absorbent Glass Mat technology delivers 3x the cycle life of conventional flooded batteries with leak-proof vibration resistance.",
        "specs": {"Capacity": "60 Ah", "Cold Cranking Amps": "680 CCA", "Technology": "AGM VRLA"}
    },
    {
        "id": "prod-6",
        "name": "OBD2 Bluetooth Diagnostic Scanner & Live Telemetry",
        "category": "Tools & Diagnostics",
        "price": 29.99,
        "price_inr": 2200,
        "rating": 5.0,
        "reviews": 210,
        "in_stock": True,
        "image": "static/img/OBD2 Bluetooth Scanner.jpeg",
        "compatibility": "All 1996+ OBD2 compliant vehicles (iOS, Android & Windows)",
        "description": "Real-time engine metrics reader. Clears check engine lights, monitors live RPM, coolant temp, fuel trims, and sensor voltages.",
        "specs": {"Interface": "Bluetooth 5.0 Low Energy", "Protocols": "CAN, ISO9141, KWP2000", "App Support": "CarBot, Torque, OBD Fusion"}
    },
    {
        "id": "prod-7",
        "name": "OEM Precision Coolant Temperature Sensor",
        "category": "Sensors & Relays",
        "price": 18.50,
        "price_inr": 1450,
        "rating": 4.6,
        "reviews": 42,
        "in_stock": True,
        "image": "static/img/Coolant Temperature Sensor.jpeg",
        "compatibility": "Universal 2-pin thermistor connector",
        "description": "Solid brass thermistor probe transmits accurate cylinder head temperature readings to your vehicle's engine control module.",
        "specs": {"Resistance": "NTC Thermistor", "Operating Range": "-40°C to +150°C", "Thread": "M12 x 1.5"}
    },
    {
        "id": "prod-8",
        "name": "Heavy-Duty EPDM Serpentine Drive Belt",
        "category": "Engine Mechanical",
        "price": 22.00,
        "price_inr": 1750,
        "rating": 4.7,
        "reviews": 38,
        "in_stock": True,
        "image": "static/img/Drive Belt.jpeg",
        "compatibility": "Ribbed serpentine drive configuration (Alternator, AC, Water pump)",
        "description": "Synthetic EPDM rubber compound resists rib cracking, tensile cord fatigue, and belt squeal under severe alternator loads.",
        "specs": {"Ribs": "6 Ribs (6PK)", "Material": "EPDM Compound", "Length": "1200mm"}
    },
    {
        "id": "prod-9",
        "name": "High-Efficiency Fuel Filter with Water Separator",
        "category": "Fluids & Filters",
        "price": 21.50,
        "price_inr": 1650,
        "rating": 4.8,
        "reviews": 51,
        "in_stock": True,
        "image": "static/img/Fuel Filter.jpeg",
        "compatibility": "In-line fuel line compatible for Petrol and Diesel systems",
        "description": "High-capacity synthetic filter media captures rust, dirt, and microscopic particulates to protect delicate fuel injectors.",
        "specs": {"Micron Rating": "5 Microns", "Burst Pressure": "15 Bar", "Inlet/Outlet": "8mm Quick-Connect"}
    },
    {
        "id": "prod-10",
        "name": "Hydraulic Reinforced Engine Mount",
        "category": "Engine Mechanical",
        "price": 48.00,
        "price_inr": 3800,
        "rating": 4.9,
        "reviews": 29,
        "in_stock": True,
        "image": "static/img/Engine Mount.jpeg",
        "compatibility": "Front/Right motor mount replacement",
        "description": "Fluid-damped hydraulic rubber mount isolates harsh engine vibrations, reducing cockpit drone and drivetrain shudder.",
        "specs": {"Type": "Hydraulic Fluid Filled", "Bushing": "Natural Rubber / Steel", "Position": "Front Right"}
    },
    {
        "id": "prod-11",
        "name": "All-Season High-Traction Performance Tire (225/45 R17)",
        "category": "Wheels & Tires",
        "price": 95.00,
        "price_inr": 7200,
        "rating": 4.9,
        "reviews": 88,
        "in_stock": True,
        "image": "static/img/tyre.jpeg",
        "compatibility": "Fits 17-inch alloy rims",
        "description": "Silica-infused asymmetrical tread pattern provides responsive wet road grip, hydroplaning resistance, and quiet highway cruising.",
        "specs": {"Size": "225/45 R17", "Speed Rating": "W (168 mph)", "Treadwear": "500 AA A"}
    }
]


# Verified Workshop Locations
WORKSHOPS = [
    {
        "id": "ws-1",
        "name": "Apex Motorsport & Dyno Tuning Center",
        "address": "402 Industrial Parkway, Tech District",
        "city": "Metro City",
        "lat": 40.7128,
        "lng": -74.0060,
        "rating": 4.9,
        "reviews_count": 240,
        "phone": "+1 (555) 342-8900",
        "hours": "Mon-Sat: 8:00 AM - 7:00 PM",
        "specialties": ["Engine Diagnostics", "Dyno Tuning", "ECU Remapping", "Turbo Systems"],
        "verified": True
    },
    {
        "id": "ws-2",
        "name": "Precision Auto Care & Master Mechanics",
        "address": "184 Grand Avenue, Automotive Row",
        "city": "Metro City",
        "lat": 40.7306,
        "lng": -73.9352,
        "rating": 4.8,
        "reviews_count": 185,
        "phone": "+1 (555) 782-4112",
        "hours": "Mon-Fri: 7:30 AM - 6:30 PM, Sat: 8:00 AM - 4:00 PM",
        "specialties": ["General Maintenance", "Brake Overhauls", "Cooling Systems", "Suspension"],
        "verified": True
    },
    {
        "id": "ws-3",
        "name": "VoltTech Hybrid & EV Specialist Garage",
        "address": "77 Green Boulevard, Energy Park",
        "city": "Metro City",
        "lat": 40.7589,
        "lng": -73.9851,
        "rating": 5.0,
        "reviews_count": 92,
        "phone": "+1 (555) 902-3341",
        "hours": "Mon-Sat: 8:30 AM - 6:00 PM",
        "specialties": ["EV Battery Diagnostics", "Hybrid Inverter Repair", "High-Voltage Systems"],
        "verified": True
    },
    {
        "id": "ws-4",
        "name": "Heritage German Auto Werkstatt (BMW / Porsche / Audi)",
        "address": "512 Highway 101, Westside Hub",
        "city": "Metro City",
        "lat": 40.6782,
        "lng": -73.9442,
        "rating": 4.9,
        "reviews_count": 310,
        "phone": "+1 (555) 612-8876",
        "hours": "Mon-Fri: 8:00 AM - 6:00 PM",
        "specialties": ["European Imports", "Transmission Rebuilding", "Factory Diagnostics"],
        "verified": True
    },
    {
        "id": "ws-5",
        "name": "QuickStop Rapid Lube & Tire Express",
        "address": "90 Central Turnpike, Sector 4",
        "city": "Metro City",
        "lat": 40.7831,
        "lng": -73.9712,
        "rating": 4.7,
        "reviews_count": 420,
        "phone": "+1 (555) 431-7722",
        "hours": "Open 7 Days: 7:00 AM - 9:00 PM",
        "specialties": ["15-Minute Oil Changes", "Tire Mount & Balance", "Safety Inspections"],
        "verified": True
    }
]


def calculate_distance_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Haversine formula to compute great-circle distance between two GPS coordinates in km."""
    R = 6371.0  # Earth's radius in kilometers
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat / 2.0)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2.0)**2
    c = 2.0 * math.atan2(math.sqrt(a), math.sqrt(1.0 - a))
    return round(R * c, 1)


def search_workshops(query: str = "", user_lat: float = None, user_lng: float = None) -> List[Dict[str, Any]]:
    """Search and sort workshops by distance or query."""
    results = []
    q = (query or "").strip().lower()
    
    for ws in WORKSHOPS:
        ws_copy = dict(ws)
        # Check text match if query provided
        if q:
            match = (
                q in ws['name'].lower() or
                q in ws['city'].lower() or
                q in ws['address'].lower() or
                any(q in s.lower() for s in ws['specialties'])
            )
            if not match:
                continue
                
        # Calculate real distance if coordinates supplied
        if user_lat is not None and user_lng is not None:
            dist = calculate_distance_km(user_lat, user_lng, ws['lat'], ws['lng'])
            ws_copy['distance_km'] = dist
            ws_copy['distance_str'] = f"{dist} km away"
        else:
            ws_copy['distance_km'] = None
            ws_copy['distance_str'] = "Location not set"
            
        results.append(ws_copy)
        
    if user_lat is not None and user_lng is not None:
        results.sort(key=lambda x: x['distance_km'])
        
    return results
