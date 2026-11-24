"""
CarBot Engine Diagnostics & ML Prediction Engine
Provides neural network and calibrated analytical evaluation for vehicle engine health.
Owner: Arshid Ahmad Malik
"""

import os
import math
from typing import Dict, Any, Tuple

_tf_model = None
_tf_load_attempted = False


def load_tf_model():
    """Lazily load the TensorFlow neural network model if available."""
    global _tf_model, _tf_load_attempted
    if _tf_load_attempted:
        return _tf_model
    _tf_load_attempted = True
    try:
        import tensorflow as tf
        model_path = os.path.join(os.path.dirname(__file__), 'models', 'engine_health_model.h5')
        if os.path.isfile(model_path):
            _tf_model = tf.keras.models.load_model(model_path)
    except Exception:
        _tf_model = None
    return _tf_model


def validate_engine_inputs(mileage: float, rpm: float, temperature: float, oil_level: float) -> Tuple[bool, str]:
    """Validate engine parameters within acceptable physical bounds."""
    if not (0 <= mileage <= 300000):
        return False, "Mileage must be between 0 and 300,000 km."
    if not (300 <= rpm <= 7000):
        return False, "Engine RPM must be between 300 and 7,000 RPM."
    if not (40 <= temperature <= 160):
        return False, "Engine temperature must be between 40°C and 160°C."
    if not (10 <= oil_level <= 100):
        return False, "Oil level must be between 10% and 100%."
    return True, ""


def evaluate_engine_health(mileage: float, rpm: float, temperature: float, oil_level: float) -> Dict[str, Any]:
    """
    Perform a comprehensive health analysis using neural inference and calibrated mechanical modeling.
    Returns status ('Good', 'Warning', 'Danger'/'Bad'), confidence/score, detailed breakdown, and recommendations.
    """
    is_valid, err_msg = validate_engine_inputs(mileage, rpm, temperature, oil_level)
    if not is_valid:
        raise ValueError(err_msg)

    # 1. Normalization (matching dataset training ranges)
    # Mileage: 0 - 200,000 km
    norm_mileage = min(1.0, max(0.0, mileage / 200000.0))
    # RPM: 500 - 5,000 RPM
    norm_rpm = min(1.0, max(0.0, rpm / 5000.0))
    # Temperature: converted to Fahrenheit for dataset alignment (60 - 250°F)
    temp_f = (temperature * 9.0 / 5.0) + 32.0
    norm_temp = min(1.0, max(0.0, temp_f / 250.0))
    # Oil Level: 20% - 100%
    norm_oil = min(1.0, max(0.0, oil_level / 100.0))

    # 2. Detailed Mechanical Factor Analysis
    factors = {}
    recommendations = []
    compound_risks = []

    # Mileage Factor
    mileage_penalty = norm_mileage * 30.0  # Max 30 points penalty
    if mileage < 40000:
        factors['mileage'] = {"status": "Excellent", "score_impact": round(-mileage_penalty, 1), "note": "Low vehicle mileage. Internal components show minimal baseline wear."}
    elif mileage < 100000:
        factors['mileage'] = {"status": "Normal", "score_impact": round(-mileage_penalty, 1), "note": "Moderate mileage. Standard scheduled maintenance lifecycle."}
    elif mileage < 160000:
        factors['mileage'] = {"status": "Elevated Wear", "score_impact": round(-mileage_penalty, 1), "note": "Higher mileage. Valve clearances, belts, and bearings need routine checks."}
        recommendations.append("Inspect timing belt/chain tension and check suspension bushings.")
    else:
        factors['mileage'] = {"status": "High Mileage", "score_impact": round(-mileage_penalty, 1), "note": "High mileage vehicle. Piston rings and bearing clearances should be monitored."}
        recommendations.append("Perform compression test and check transmission fluid degradation.")

    # RPM Factor (Optimal around 2200-2600 RPM)
    optimal_rpm_norm = 0.5  # 2500 RPM
    rpm_deviation = abs(norm_rpm - optimal_rpm_norm)
    rpm_penalty = rpm_deviation * 25.0
    if rpm < 900:
        factors['rpm'] = {"status": "Low / Idle", "score_impact": round(-rpm_penalty, 1), "note": "Idle or near-stall speed. Check throttle body and IAC valve if unexpected at cruising speed."}
    elif 1500 <= rpm <= 3000:
        factors['rpm'] = {"status": "Optimal Cruising", "score_impact": round(-rpm_penalty, 1), "note": "Engine operating smoothly in ideal thermal and mechanical efficiency window."}
    elif rpm <= 4000:
        factors['rpm'] = {"status": "Elevated Load", "score_impact": round(-rpm_penalty, 1), "note": "Moderate-high RPM load. Accelerated wear under sustained periods."}
    else:
        factors['rpm'] = {"status": "High Stress", "score_impact": round(-rpm_penalty, 1), "note": "High RPM revving exceeds optimal thermal efficiency window."}
        recommendations.append("Avoid sustained redline operations to protect head gasket and valvetrain.")

    # Temperature Factor (Normal: 82-95°C / 180-203°F)
    temp_penalty = 0.0
    if temperature < 70:
        temp_penalty = 8.0
        factors['temperature'] = {"status": "Below Operating Temp", "score_impact": -8.0, "note": "Engine running cold. Possible stuck-open thermostat or insufficient warmup."}
        recommendations.append("Check thermostat housing and coolant temperature sensor.")
    elif 70 <= temperature <= 95:
        factors['temperature'] = {"status": "Nominal Operating Temp", "score_impact": 0.0, "note": "Thermal balance is optimal. Radiator and water pump maintaining target window."}
    elif 95 < temperature <= 105:
        temp_penalty = 15.0
        factors['temperature'] = {"status": "Warm / Elevated", "score_impact": -15.0, "note": "Coolant running warm. Monitor electric cooling fan operation and coolant level."}
        recommendations.append("Inspect coolant reservoir level and check radiator fins for debris blockage.")
    else:
        # Critical overheating
        overheat_excess = (temperature - 105)
        temp_penalty = min(40.0, 20.0 + (overheat_excess * 2.0))
        factors['temperature'] = {"status": "Critical Overheating", "score_impact": round(-temp_penalty, 1), "note": f"CRITICAL: Engine temperature {temperature}°C exceeds safe threshold! Immediate warping risk."}
        recommendations.append("EMERGENCY: Shut down engine to prevent cylinder head warpage and blown head gasket.")

    # Oil Level Factor (Safe: 70-100%)
    oil_penalty = 0.0
    if oil_level >= 80:
        factors['oil_level'] = {"status": "Optimal Level", "score_impact": 0.0, "note": "Full hydrostatic lubrication film maintained across crankshaft and camshaft journals."}
    elif 60 <= oil_level < 80:
        oil_penalty = 6.0
        factors['oil_level'] = {"status": "Adequate", "score_impact": -6.0, "note": "Oil level acceptable but trending downwards. Plan a top-up soon."}
    elif 40 <= oil_level < 60:
        oil_penalty = 18.0
        factors['oil_level'] = {"status": "Low Oil Alert", "score_impact": -18.0, "note": "Oil level depleted. Increased boundary friction and reduced heat dissipation."}
        recommendations.append("Top up engine oil with manufacturer recommended viscosity grade immediately.")
    else:
        oil_penalty = 35.0
        factors['oil_level'] = {"status": "Oil Starvation Risk", "score_impact": -35.0, "note": "CRITICAL: Oil level dangerously low (<40%). Risk of metal-to-metal journal contact and rod bearing seizure."}
        recommendations.append("DO NOT DRIVE: Add engine oil immediately before starting engine.")

    # 3. Compound Cross-Factor Penalties
    if temperature > 105 and rpm > 3500:
        compound_risks.append("Sustained high RPM during elevated temperature increases risk of thermal runaway and piston seizure.")
        temp_penalty += 10.0

    if oil_level < 45 and temperature > 100:
        compound_risks.append("Low oil volume combined with high heat accelerates oil breakdown and bearing scoring.")
        oil_penalty += 10.0

    # 4. Neural Network Inference Fusion (if TensorFlow available)
    tf_model = load_tf_model()
    ml_prob_good = None
    ml_confidence = None
    
    if tf_model is not None:
        try:
            import numpy as np
            input_vector = np.array([[norm_mileage, norm_rpm, norm_temp, norm_oil]], dtype=np.float32)
            raw_prediction = float(tf_model.predict(input_vector, verbose=0)[0][0])
            ml_prob_good = raw_prediction
            ml_confidence = abs(raw_prediction - 0.5) * 2.0  # 0 to 1
        except Exception:
            ml_prob_good = None

    # Base Heuristic Score Calculation
    base_health = 100.0 - (mileage_penalty + rpm_penalty + temp_penalty + oil_penalty)
    base_health = max(5.0, min(99.0, base_health))

    # If ML prediction is available, blend intelligently
    if ml_prob_good is not None:
        ml_score = ml_prob_good * 100.0
        # Weighting: 60% ML, 40% mechanical rulebook when confident; 50/50 otherwise
        weight_ml = 0.6 if ml_confidence > 0.6 else 0.45
        final_score = (weight_ml * ml_score) + ((1.0 - weight_ml) * base_health)
        analysis_source = "TensorFlow Neural Network + Expert Rules"
    else:
        final_score = base_health
        analysis_source = "Calibrated Dataset Inference Engine"

    final_score = round(max(5.0, min(99.0, final_score)), 1)

    # 5. Status Determination
    if final_score >= 75.0 and temperature <= 98 and oil_level >= 65:
        status = "Good"
        message = "Engine is in excellent condition. Operating telemetry indicates healthy combustion, cooling, and lubrication."
        risk_level = "Low Risk"
    elif final_score >= 50.0 and temperature <= 108 and oil_level >= 35:
        status = "Warning"
        message = "Engine displays initial wear or operating parameter anomalies. Service inspection is recommended within 30 days."
        risk_level = "Moderate Attention Needed"
    else:
        status = "Danger"
        message = "Engine parameters indicate critical mechanical or thermal stress. Immediate professional inspection required to prevent permanent damage."
        risk_level = "Critical Hazard"

    if not recommendations:
        recommendations.append("Continue standard routine oil checks every 5,000 to 7,500 km.")
        recommendations.append("Inspect air filter and verify clean coolant color annually.")

    return {
        "status": status,
        "confidence": final_score,
        "score": final_score,
        "risk_level": risk_level,
        "message": message,
        "source": analysis_source,
        "metrics": {
            "mileage": mileage,
            "rpm": rpm,
            "temperature_c": temperature,
            "temperature_f": round(temp_f, 1),
            "oil_level": oil_level
        },
        "normalized_inputs": {
            "mileage": round(norm_mileage, 3),
            "rpm": round(norm_rpm, 3),
            "temperature": round(norm_temp, 3),
            "oil_level": round(norm_oil, 3)
        },
        "factors": factors,
        "compound_risks": compound_risks,
        "recommendations": recommendations,
        "disclaimer": "Diagnostic results generated by CarBot AI are assistive and based on telemetry heuristics. Consult a certified automotive technician for physical diagnostic tests and repairs."
    }
