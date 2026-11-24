"""
CarBot Transparent Automotive Repair & Maintenance Cost Estimator
Calculates itemized estimates (parts, labour, consumables, diagnostics, taxes, towing)
with transparent uncertainty ranges.
Owner: Arshid Ahmad Malik
"""

from typing import Dict, Any, List, Optional

# Standard automotive service and repair benchmarks
REPAIR_JOBS: Dict[str, Dict[str, Any]] = {
    "brake_pads_rotors": {
        "title": "Front Brake Pads & Rotors Replacement",
        "category": "Braking",
        "labor_hours": 1.5,
        "hourly_rate": 80.0,
        "parts_cost": 125.0,
        "consumables": 15.0,
        "diagnostic_fee": 0.0,
        "description": "Removal and replacement of front ceramic disc pads and vented rotors, with slider pin lubrication and fluid check.",
        "compatible_parts": ["Ceramic Disc Brake Pads", "DOT4 Synthetic Brake Fluid"],
        "recommended_specialist": "Brake & Suspension Specialist"
    },
    "oil_filter_service": {
        "title": "Full Synthetic Oil & Filter Service",
        "category": "Lubricants & Maintenance",
        "labor_hours": 0.6,
        "hourly_rate": 75.0,
        "parts_cost": 48.0,
        "consumables": 8.0,
        "diagnostic_fee": 0.0,
        "description": "Drain and refill 5L synthetic motor oil (5W-30/0W-20), OEM spin-on filter replacement, and multi-point safety inspection.",
        "compatible_parts": ["High-Flow Synthetic Engine Oil (5W-30)", "OEM Oil Filter"],
        "recommended_specialist": "Multi-Brand Workshop / Rapid Lube"
    },
    "ac_compressor_recharge": {
        "title": "AC Compressor Replacement & System Recharge",
        "category": "HVAC",
        "labor_hours": 3.0,
        "hourly_rate": 90.0,
        "parts_cost": 310.0,
        "consumables": 45.0,
        "diagnostic_fee": 40.0,
        "description": "Evacuate refrigerant, replace AC compressor and receiver-drier, vacuum leak test, and recharge with R134a/R1234yf.",
        "compatible_parts": ["OEM AC Compressor", "Cabin Micro-Air Filter"],
        "recommended_specialist": "Car AC & Climate Control Specialist"
    },
    "clutch_kit_overhaul": {
        "title": "Complete Clutch Kit & Pressure Plate Overhaul",
        "category": "Transmission and drivetrain",
        "labor_hours": 4.5,
        "hourly_rate": 95.0,
        "parts_cost": 240.0,
        "consumables": 35.0,
        "diagnostic_fee": 0.0,
        "description": "Gearbox removal, clutch disc, pressure plate, and throw-out release bearing replacement with flywheel resurfacing.",
        "compatible_parts": ["Performance Clutch Kit", "Gearbox Transmission Fluid"],
        "recommended_specialist": "Transmission & Drivetrain Workshop"
    },
    "suspension_struts": {
        "title": "Front Suspension Strut & Shock Replacement (Pair)",
        "category": "Suspension and steering",
        "labor_hours": 2.2,
        "hourly_rate": 85.0,
        "parts_cost": 190.0,
        "consumables": 20.0,
        "diagnostic_fee": 0.0,
        "description": "Replacement of left and right front gas-pressurized strut assemblies, upper strut mounts, and bump stops.",
        "compatible_parts": ["Gas-Charged Shock Absorber Set", "Heavy-Duty Strut Mount"],
        "recommended_specialist": "Suspension & Wheel Alignment Hub"
    },
    "battery_replacement": {
        "title": "12V AGM Car Battery Replacement & Alternator Test",
        "category": "Electrical",
        "labor_hours": 0.4,
        "hourly_rate": 70.0,
        "parts_cost": 130.0,
        "consumables": 5.0,
        "diagnostic_fee": 0.0,
        "description": "Battery terminal cleaning, removal and fitment of high-capacity AGM battery, memory-saver ECU preservation, and charge test.",
        "compatible_parts": ["High-Capacity AGM 12V Car Battery", "Anti-Corrosion Terminal Spray"],
        "recommended_specialist": "Battery & Electrical Specialist"
    },
    "diagnostic_scan": {
        "title": "Full OBD-II Diagnostic Scan & Fault Code Analysis",
        "category": "Electrical",
        "labor_hours": 0.8,
        "hourly_rate": 80.0,
        "parts_cost": 0.0,
        "consumables": 0.0,
        "diagnostic_fee": 65.0,
        "description": "Comprehensive scan across ECU, TCU, ABS, and SRS modules. Live sensor stream evaluation and clear fault guidance.",
        "compatible_parts": ["OBD2 Bluetooth Diagnostic Scanner"],
        "recommended_specialist": "Diagnostic & Electronics Specialist"
    },
    "towing_recovery": {
        "title": "Flatbed Towing & Emergency Roadside Breakdown",
        "category": "Towing & Roadside Assistance",
        "labor_hours": 1.0,
        "hourly_rate": 75.0,
        "parts_cost": 0.0,
        "consumables": 0.0,
        "diagnostic_fee": 0.0,
        "towing_base": 65.0,
        "description": "24/7 hydraulic flatbed dispatch with soft wheel straps, roadside extraction, and delivery to designated repair garage.",
        "compatible_parts": [],
        "recommended_specialist": "Towing & Roadside Assistance"
    },
    "pre_purchase_inspection": {
        "title": "120-Point Comprehensive Vehicle Pre-Purchase Inspection",
        "category": "Vehicle Inspection",
        "labor_hours": 1.8,
        "hourly_rate": 80.0,
        "parts_cost": 0.0,
        "consumables": 0.0,
        "diagnostic_fee": 120.0,
        "description": "Structural body analysis, paint depth inspection, computer diagnostic scan, suspension play check, and road test report.",
        "compatible_parts": [],
        "recommended_specialist": "Authorized Inspection Center"
    },
    "spark_plugs_ignition": {
        "title": "Iridium Spark Plugs & Ignition Coil Replacement",
        "category": "Engine",
        "labor_hours": 1.0,
        "hourly_rate": 80.0,
        "parts_cost": 65.0,
        "consumables": 10.0,
        "diagnostic_fee": 0.0,
        "description": "Removal of old plugs, dielectric grease application, torque-spec installation of laser iridium plugs, and coil inspection.",
        "compatible_parts": ["Iridium Power Spark Plugs (Set of 4)"],
        "recommended_specialist": "Independent Mechanic & Engine Specialist"
    }
}


def calculate_repair_estimate(
    job_key: str,
    vehicle_make: str = "Honda",
    vehicle_model: str = "Civic",
    vehicle_year: int = 2022,
    location_tier: str = "standard",
    include_towing: bool = False
) -> Dict[str, Any]:
    """
    Computes an itemized automotive repair estimate.
    Includes parts, labor, consumables, diagnostics, taxes, and uncertainty range.
    """
    job = REPAIR_JOBS.get(job_key, REPAIR_JOBS["oil_filter_service"])

    # Vehicle luxury / complexity multiplier
    make_lower = (vehicle_make or "").lower()
    complexity_mult = 1.0
    if any(m in make_lower for m in ["bmw", "mercedes", "audi", "porsche", "volvo"]):
        complexity_mult = 1.35  # Premium European higher labor/parts complexity
    elif any(m in make_lower for m in ["tesla", "electric", "ev"]):
        complexity_mult = 1.25  # High-voltage safety protocols
    elif any(m in make_lower for m in ["toyota", "honda", "hyundai", "ford", "chevrolet", "suzuki", "maruti"]):
        complexity_mult = 1.00  # High volume standard availability

    # Location rate multiplier
    loc_mult = 1.15 if location_tier == "metro" else 1.0

    labor_hours = job["labor_hours"]
    hourly_rate = round(job["hourly_rate"] * loc_mult, 2)
    labor_cost = round(labor_hours * hourly_rate * complexity_mult, 2)
    parts_cost = round(job["parts_cost"] * complexity_mult, 2)
    consumables = round(job["consumables"], 2)
    diagnostic_fee = round(job.get("diagnostic_fee", 0.0), 2)
    towing_charge = 65.0 if include_towing or job_key == "towing_recovery" else 0.0

    subtotal = labor_cost + parts_cost + consumables + diagnostic_fee + towing_charge
    tax = round(subtotal * 0.08, 2)  # 8% estimated tax
    total_estimate = round(subtotal + tax, 2)

    # Calculate 15% uncertainty interval for model estimate
    min_range = round(total_estimate * 0.88, 2)
    max_range = round(total_estimate * 1.15, 2)

    # In INR equivalents
    usd_to_inr = 83.0
    total_inr = round(total_estimate * usd_to_inr, 2)
    min_inr = round(min_range * usd_to_inr, 2)
    max_inr = round(max_range * usd_to_inr, 2)

    return {
        "job_key": job_key,
        "title": job["title"],
        "category": job["category"],
        "vehicle": f"{vehicle_year} {vehicle_make} {vehicle_model}".strip(),
        "description": job["description"],
        "recommended_specialist": job["recommended_specialist"],
        "compatible_parts": job.get("compatible_parts", []),
        "breakdown": {
            "parts_cost": parts_cost,
            "parts_cost_inr": round(parts_cost * usd_to_inr, 2),
            "labor_hours": labor_hours,
            "hourly_rate": hourly_rate,
            "labor_cost": labor_cost,
            "labor_cost_inr": round(labor_cost * usd_to_inr, 2),
            "consumables": consumables,
            "consumables_inr": round(consumables * usd_to_inr, 2),
            "diagnostic_fee": diagnostic_fee,
            "diagnostic_fee_inr": round(diagnostic_fee * usd_to_inr, 2),
            "towing_charge": towing_charge,
            "towing_charge_inr": round(towing_charge * usd_to_inr, 2),
            "tax": tax,
            "tax_inr": round(tax * usd_to_inr, 2),
        },
        "total_estimate": total_estimate,
        "total_estimate_inr": total_inr,
        "estimate_range": f"${min_range} - ${max_range}",
        "estimate_range_inr": f"₹{min_inr:,.0f} - ₹{max_inr:,.0f}",
        "confidence_level": "Indicative Model Benchmark (±12%)",
        "disclaimer": "This is a model-based cost estimate based on standard industry labor times and genuine component pricing. Actual quotes may vary depending on on-site vehicle inspection."
    }
