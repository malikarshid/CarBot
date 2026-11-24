"""
CarBot Automotive Assistant & AI Chatbot Service
Provides intelligent automotive diagnostics, advice, and conversation.
Supports external LLM providers (Gemini, OpenAI, Groq) with robust local domain expert fallback.
Owner: Arshid Ahmad Malik
"""

import os
import re
import json
import logging
from typing import Dict, Any, Optional

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """You are CarBot, an elite smart automotive assistant and vehicle diagnostics specialist created for and owned by Arshid Ahmad Malik.
Your role:
- Provide clear, accurate, practical automotive mechanical diagnostics, maintenance advice, and troubleshooting.
- Explain technical topics simply (RPM, engine temperature, oil pressure, OBD-II codes, braking systems, battery health).
- Provide step-by-step troubleshooting when a user describes symptoms (strange noises, leaks, vibrations, smoke).
- Maintain a professional, encouraging, high-tech automotive tone.
- Emphasize driver safety when detecting hazards (e.g., severe overheating, brake failure, oil starvation).
"""


def _query_external_llm(user_message: str) -> Optional[str]:
    """Attempt to contact configured LLM provider if credentials exist."""
    gemini_key = os.environ.get('GEMINI_API_KEY')
    openai_key = os.environ.get('OPENAI_API_KEY')
    groq_key = os.environ.get('GROQ_API_KEY')
    
    # 1. Google Gemini Provider
    if gemini_key:
        try:
            import urllib.request
            url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={gemini_key}"
            payload = {
                "contents": [
                    {"role": "user", "parts": [{"text": f"{SYSTEM_PROMPT}\n\nUser Question: {user_message}"}]}
                ],
                "generationConfig": {"temperature": 0.4, "maxOutputTokens": 800}
            }
            req = urllib.request.Request(
                url,
                data=json.dumps(payload).encode('utf-8'),
                headers={'Content-Type': 'application/json'},
                method='POST'
            )
            with urllib.request.urlopen(req, timeout=8) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode('utf-8'))
                    text = data['candidates'][0]['content']['parts'][0]['text']
                    return text.strip()
        except Exception as e:
            logger.warning(f"Gemini API request failed: {e}")

    # 2. OpenAI / Groq Compatible Provider
    api_key = openai_key or groq_key
    if api_key:
        try:
            import urllib.request
            is_groq = bool(groq_key)
            endpoint = "https://api.groq.com/openai/v1/chat/completions" if is_groq else "https://api.openai.com/v1/chat/completions"
            model = "llama-3.1-8b-instant" if is_groq else "gpt-3.5-turbo"
            payload = {
                "model": model,
                "messages": [
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": user_message}
                ],
                "temperature": 0.5,
                "max_tokens": 500
            }
            req = urllib.request.Request(
                endpoint,
                data=json.dumps(payload).encode('utf-8'),
                headers={
                    'Content-Type': 'application/json',
                    'Authorization': f'Bearer {api_key}'
                },
                method='POST'
            )
            with urllib.request.urlopen(req, timeout=8) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode('utf-8'))
                    return data['choices'][0]['message']['content'].strip()
        except Exception as e:
            logger.warning(f"External AI API request failed: {e}")

    return None


def get_expert_response(message: str) -> str:
    """
    Intelligent domain expert fallback rule engine for automotive queries.
    Provides comprehensive, structured advice for hundreds of car issues.
    """
    msg = str(message or '').strip().lower()
    
    # 1. Greetings & System Identity
    if any(k in msg for k in ['who made', 'who created', 'creator', 'owner', 'who are you', 'what is carbot', 'arshid', 'author', 'who built']):
        return (
            "I am **CarBot**, your smart automotive assistant! I was created for and belong to **Arshid Ahmad Malik**.\n\n"
            "My capabilities include:\n"
            "• **Engine Health Prediction**: Machine-learning powered telemetry analysis (RPM, temperature, oil pressure, mileage).\n"
            "• **Vehicle Management**: Digital garage to log, monitor, and update your vehicles.\n"
            "• **Workshop Locator**: GPS and manual search for certified nearby repair garages.\n"
            "• **Car Parts Catalog**: High-performance spare parts and accessories with shopping cart.\n"
            "• **Mechanical Advice**: Troubleshooting noises, OBD-II codes, fluid levels, and maintenance schedules."
        )

    if any(k in msg for k in ['hello', 'hi', 'hey', 'good morning', 'good afternoon', 'good evening', 'greetings']):
        return (
            "Hello! I'm **CarBot**, your smart automotive diagnostic assistant.\n\n"
            "How can I help you today? You can ask me about:\n"
            "• Engine symptoms (strange knocking, overheating, low oil pressure)\n"
            "• Diagnostic trouble codes (like P0300, P0420)\n"
            "• Maintenance schedules & fluid recommendations\n"
            "• Nearby workshops and genuine replacement parts"
        )

    # 2. OBD-II Trouble Codes
    obd_match = re.search(r'\b(p[0-9]{4})\b', msg)
    if obd_match:
        code = obd_match.group(1).upper()
        code_db = {
            "P0300": ("Random/Multiple Cylinder Misfire Detected", "Causes: Worn spark plugs, failing ignition coil packs, clogged fuel injectors, or low fuel pressure. Immediate step: Check ignition wires and spark plugs."),
            "P0301": ("Cylinder 1 Misfire Detected", "Check spark plug #1, ignition coil #1, and injector harness connection."),
            "P0420": ("Catalyst System Efficiency Below Threshold (Bank 1)", "Causes: Degrading catalytic converter, faulty downstream O2 sensor, or exhaust leak upstream of the cat. Check O2 sensor live data before replacing catalytic converter."),
            "P0171": ("System Too Lean (Bank 1)", "Causes: Vacuum leak downstream of MAF sensor, dirty mass airflow sensor, weak fuel pump, or clogged fuel filter. Clean MAF with electrical contact cleaner and smoke-test intake for air leaks."),
            "P0440": ("Evaporative Emission Control (EVAP) Malfunction", "Causes: Loose, cracked, or missing fuel gas cap, purge valve solenoid stuck open, or EVAP charcoal canister leak. Check gas cap seal first."),
            "P0128": ("Coolant Thermostat (Coolant Temp Below Regulating Temp)", "Causes: Thermostat stuck open, faulty coolant temperature sensor, or low coolant level. Replace thermostat to restore optimal operating temperature.")
        }
        if code in code_db:
            title, fix = code_db[code]
            return f"**Diagnostic Trouble Code {code}**: *{title}*\n\n**Analysis & Actions:**\n{fix}\n\nWould you like me to recommend replacement parts or locate a nearby technician?"
        return f"**Diagnostic Trouble Code {code}** detected: This code indicates an anomaly flagged by your car's Engine Control Unit (ECU). Connect an OBD-II scanner to review live freeze-frame data (fuel trims, RPM, coolant temp) to isolate whether the issue is electrical, fuel delivery, or ignition related."

    # 3. Engine Health & Diagnostics
    if any(k in msg for k in ['engine', 'health', 'diagnostic', 'rpm', 'temperature', 'mileage']):
        if 'overheat' in msg or 'hot' in msg or 'temperature' in msg:
            return (
                "**Engine Temperature & Overheating Guide:**\n\n"
                "• **Normal Range:** 82°C – 95°C (180°F – 203°F).\n"
                "• **Warning Zone:** 96°C – 105°C (Elevated thermal load).\n"
                "• **Critical Hazard:** >105°C (>221°F) — Warping of aluminum cylinder heads and blown head gasket danger!\n\n"
                "**If your engine is overheating right now:**\n"
                "1. Safely pull over and turn the heater on full blast (acts as secondary radiator).\n"
                "2. Turn off the engine.\n"
                "3. **NEVER open the radiator cap while the engine is hot** — pressurized boiling steam will cause severe burns.\n"
                "4. Check for visible coolant leaks beneath the vehicle once cooled."
            )
        if 'rpm' in msg:
            return (
                "**Engine RPM Analysis:**\n\n"
                "• **Idle Range:** 650 – 900 RPM (Should be smooth with minimal vibration).\n"
                "• **Cruising Powerband:** 2,000 – 2,800 RPM (Optimal fuel economy and hydraulic lubrication).\n"
                "• **Redline Caution:** >4,500 – 6,000+ RPM (High mechanical strain on connecting rod bearings).\n\n"
                "*Tip:* A fluctuating or surging RPM at idle typically points to a dirty throttle body, vacuum leak, or faulty Idle Air Control (IAC) valve."
            )
        return (
            "You can evaluate your engine's health right on our **Dashboard**! Input your:\n"
            "• **Engine RPM** (500 – 5,000 RPM)\n"
            "• **Coolant Temperature** (60°C – 150°C)\n"
            "• **Oil Level** (20% – 100%)\n"
            "• **Vehicle Mileage** (0 – 200,000 km)\n\n"
            "Our dual-inference engine will calculate a precise health score, identify compound thermal-pressure risks, and outline actionable maintenance recommendations."
        )

    # 4. Oil & Lubrication
    if any(k in msg for k in ['oil', 'lubricant', 'filter', 'viscosity']):
        return (
            "**Engine Oil & Lubrication Insights:**\n\n"
            "• **Oil Level Importance:** Maintaining 80-100% capacity ensures a continuous hydrodynamic fluid wedge between crankshaft journals and rod bearings. Falling below 40% causes oil cavitation, starvation, and engine knock.\n"
            "• **Change Intervals:**\n"
            "  - Full Synthetic: 8,000 – 12,000 km (or 1 year)\n"
            "  - Conventional Mineral: 5,000 km (or 6 months)\n"
            "• **Oil Viscosity:** Check your oil filler cap for the OEM spec (e.g., 0W-20, 5W-30, 5W-40).\n\n"
            "You can find genuine oil filters and premium synthetic motor oils in our **Products** catalog!"
        )

    # 5. Brakes & Suspension
    if any(k in msg for k in ['brake', 'pad', 'squeak', 'vibration', 'rotor', 'stopping']):
        return (
            "**Brake System Diagnostic:**\n\n"
            "• **High-Pitched Squeal:** Acoustic wear indicators on your brake pads are touching the rotor. Time to replace brake pads.\n"
            "• **Metal-on-Metal Grinding:** Pads are completely worn through to the backing plate; rotors are being gouged and must be turned or replaced.\n"
            "• **Vibration / Pulsing in Pedal:** Warped front brake rotors or uneven pad material deposition.\n"
            "• **Spongy Pedal:** Air trapped in hydraulic brake fluid lines or degraded brake fluid (hygroscopic moisture absorption). Requires bleeding.\n\n"
            "Visit our **Products** tab to view ceramic brake pads and fluid testers."
        )

    # 6. Battery & Electrical
    if any(k in msg for k in ['battery', 'alternator', 'starter', 'charge', 'jump']):
        return (
            "**Battery & Starting System:**\n\n"
            "• **Testing Voltage:**\n"
            "  - Engine Off: 12.4V to 12.7V (100% charged). Below 12.0V indicates deep discharge.\n"
            "  - Engine Running: 13.8V to 14.4V (Healthy alternator charging output).\n"
            "• **Rapid Clicking Noise on Crank:** Insufficient battery amperage to engage starter solenoid.\n"
            "• **Lifespan:** Automotive 12V lead-acid and AGM batteries typically last 3 to 5 years."
        )

    # 7. Workshops, Mechanics & Towing
    if any(k in msg for k in ['workshop', 'mechanic', 'garage', 'repair shop', 'service center', 'towing', 'tow truck', 'battery shop', 'near me', 'nearby']):
        if 'tow' in msg or 'breakdown' in msg or 'stuck' in msg:
            return (
                "**Emergency Towing & Roadside Assistance:**\n\n"
                "• **Immediate Action:** Move to a safe location away from moving traffic and turn on hazard flashers.\n"
                "• **Guardian Angel 24/7 Towing**: Available on-call at `+1 (555) 762-8697` (Flatbed recovery for AWD/Low-clearance vehicles).\n"
                "• **VoltMax Mobile Jumpstart**: Available for dead battery emergencies at `+1 (555) 911-2288`.\n\n"
                "You can view all emergency roadside and towing operators on our interactive **Workshops** map!"
            )
        return (
            "**Looking for a certified workshop or specialist?**\n\n"
            "Head over to our **Workshops & Service Hub**! You can enable GPS or enter any city or PIN code to find verified providers across 19 categories:\n"
            "• **Independent Mechanics & Garages**: Local certified technicians for routine maintenance.\n"
            "• **Authorized Brand Centers**: Factory diagnostics for BMW, Toyota, Honda, and Mercedes.\n"
            "• **Specialized Centers**: AC Climate Control, 3D Wheel Alignment, Transmission Rebuilding, and EV High-Voltage specialists.\n"
            "• **Instant Quote Request**: Submit an online enquiry directly through CarBot with transparent estimates."
        )

    # 8. Parts & Multi-Seller Price Comparison
    if any(k in msg for k in ['part', 'shop', 'product', 'buy', 'purchase', 'price', 'cart', 'cheapest', 'compare', 'spark plug', 'filter', 'brake pad', 'tire', 'battery']):
        try:
            import database
            import services.pricing_service as pricing_service
            # Search database for relevant parts
            search_term = "brake" if "brake" in msg else ("spark" if "spark" in msg else ("oil" if "oil" in msg else ("battery" if "battery" in msg else "")))
            parts = database.get_all_parts(query=search_term, limit=2)
            if parts:
                p = parts[0]
                offers = database.get_part_offers(p['id'])
                comp = pricing_service.evaluate_part_offers(offers, sort_by="cheapest_total")
                best = comp.get('best_offer')
                best_info = f"\n\n**Cheapest Verified Offer**: ${best['total_cost']} by *{best['seller_name']}* ({best['condition']}) with {best.get('delivery_days', 2)}-day delivery." if best else ""
                return (
                    f"**CarBot Spare Parts Intelligence**:\n\n"
                    f"Found: **{p['name']}** ({p['brand']})\n"
                    f"• **Category**: {p['category']}\n"
                    f"• **OEM Part #**: `{p.get('oem_number', 'OEM-Standard')}`\n"
                    f"• **Base Price**: ${p['base_price']} (₹{p['price_inr']:,.0f})\n"
                    f"• **Verified Sellers**: {len(offers)} active supplier offers.{best_info}\n\n"
                    f"Visit our **Parts Shop** to use the 'Find the Best Price' comparison tool and verify exact fitment for your vehicle!"
                )
        except Exception:
            pass

        return (
            "Our **Car Parts Marketplace** covers 15 comprehensive automotive categories:\n\n"
            "• **Engine & Ignition**: NGK Laser Iridium Plugs, Bosch Air Filters, Timing Belts\n"
            "• **Braking**: Brembo Ceramic Disc Pads, Rotors, DOT4 Fluid\n"
            "• **Electrical**: Exide AGM 12V 70Ah Batteries, Alternators, Starter Motors\n"
            "• **Suspension & Steering**: Bilstein Gas-Pressurized Struts, Control Arms\n"
            "• **EV Components**: Type 2 Fast Charging Cables, Low-Rolling Resistance Tyres\n\n"
            "Every part features our **'Find the Best Price'** tool, comparing verified sellers by lowest total cost, genuine OEM condition, and delivery speed."
        )

    # 9. Repair Cost Estimation
    if any(k in msg for k in ['cost', 'estimate', 'how much', 'labor', 'quote', 'repair price', 'charge']):
        try:
            import services.repair_estimator as repair_estimator
            job_key = "brake_pads_rotors" if "brake" in msg else ("ac_compressor_recharge" if "ac" in msg or "air con" in msg else ("clutch_kit_overhaul" if "clutch" in msg else "oil_filter_service"))
            est = repair_estimator.calculate_repair_estimate(job_key)
            b = est['breakdown']
            return (
                f"**Repair Cost Estimate: {est['title']}**\n\n"
                f"• **Parts**: ${b['parts_cost']} (₹{b['parts_cost_inr']:,.0f})\n"
                f"• **Labor ({b['labor_hours']} hrs @ ${b['hourly_rate']}/hr)**: ${b['labor_cost']} (₹{b['labor_cost_inr']:,.0f})\n"
                f"• **Consumables & Fluid**: ${b['consumables']} | **Taxes**: ${b['tax']}\n"
                f"• **Estimated Total Range**: **{est['estimate_range']}** ({est['estimate_range_inr']})\n\n"
                f"*{est['disclaimer']}*\n\n"
                f"Would you like to request quotes from nearby certified workshops?"
            )
        except Exception:
            pass

    # 10. Generic Fallback
    return (
        "I'm here to assist with any automotive question!\n\n"
        "You can ask me about:\n"
        "• **Parts & Price Comparison**: (e.g., 'Cheapest brake pads for my car', 'Compare spark plug prices')\n"
        "• **Nearby Workshops**: (e.g., 'Mechanic near me', 'Find 24/7 towing', 'AC repair specialist')\n"
        "• **Repair Cost Estimates**: (e.g., 'How much to replace brake pads?', 'Cost of oil change')\n"
        "• **Diagnostic Trouble Codes**: (e.g., 'What does code P0300 mean?')\n"
        "• **Symptom Troubleshooting**: (strange engine knocking, spongy brakes, overheating)\n\n"
        "What vehicle make, model, or mechanical question can I investigate for you?"
    )


def process_chat_message(message: str) -> str:
    """Process a user message: tries external AI if configured, otherwise uses expert engine."""
    clean_msg = str(message or '').strip()
    if not clean_msg:
        return "Please ask a car-related question, and I'll be glad to help!"
        
    external_reply = _query_external_llm(clean_msg)
    if external_reply:
        return external_reply
        
    return get_expert_response(clean_msg)
