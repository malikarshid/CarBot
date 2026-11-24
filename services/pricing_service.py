"""
CarBot Multi-Seller Price Comparison & Offer Evaluation Service
Powers "Find the Best Price" for Automotive Spare Parts.
Owner: Arshid Ahmad Malik
"""

from typing import List, Dict, Any, Optional


def evaluate_part_offers(offers: List[Dict[str, Any]], sort_by: str = "cheapest_total", estimated_tax_rate: float = 0.08) -> Dict[str, Any]:
    """
    Evaluates, ranks, and compares multiple seller offers for an automotive part.
    Computes estimated total cost = (item price + delivery fee + applicable taxes).
    Groups like-for-like by condition: New OEM vs New Genuine vs Aftermarket vs Refurbished vs Used.
    """
    if not offers:
        return {
            "total_offers": 0,
            "lowest_price": 0.0,
            "lowest_total_cost": 0.0,
            "best_offer": None,
            "condition_groups": {},
            "sorted_offers": [],
            "comparison_summary": "No active seller offers found for this part."
        }

    processed_offers = []
    for offer in offers:
        item = dict(offer)
        price = float(item.get("price", 0.0))
        delivery = float(item.get("delivery_charge", 0.0))
        price_inr = float(item.get("price_inr", price * 83.0))
        delivery_inr = float(item.get("delivery_charge_inr", delivery * 83.0))

        # Compute transparent total cost
        tax = round(price * estimated_tax_rate, 2)
        tax_inr = round(price_inr * estimated_tax_rate, 2)
        total_cost = round(price + delivery + tax, 2)
        total_cost_inr = round(price_inr + delivery_inr + tax_inr, 2)

        item["delivery_charge"] = delivery
        item["delivery_cost"] = delivery
        item["tax"] = tax
        item["tax_inr"] = tax_inr
        item["total_cost"] = total_cost
        item["total_cost_inr"] = total_cost_inr

        # Calculate a transparent value score: (Rating / Total Cost) * 100
        rating = float(item.get("seller_rating", 4.0))
        item["value_score"] = round((rating / (total_cost if total_cost > 0 else 1.0)) * 100, 2)

        processed_offers.append(item)

    # Sort offers based on selected preference
    if sort_by == "cheapest_total" or sort_by == "lowest_cost":
        processed_offers.sort(key=lambda x: x["total_cost"])
    elif sort_by == "best_value":
        processed_offers.sort(key=lambda x: (x["value_score"], x["seller_rating"]), reverse=True)
    elif sort_by == "genuine_only":
        def genuine_priority(x):
            cond = x.get("condition", "").lower()
            if "oem" in cond:
                return (0, x["total_cost"])
            elif "genuine" in cond:
                return (1, x["total_cost"])
            elif "aftermarket" in cond:
                return (2, x["total_cost"])
            return (3, x["total_cost"])
        processed_offers.sort(key=genuine_priority)
    elif sort_by == "highest_rating":
        processed_offers.sort(key=lambda x: (x.get("seller_rating", 0.0), -x["total_cost"]), reverse=True)
    elif sort_by == "fastest_delivery":
        processed_offers.sort(key=lambda x: (x.get("delivery_days", 99), x["total_cost"]))
    elif sort_by == "nearest":
        processed_offers.sort(key=lambda x: (x.get("distance_km") is None, x.get("distance_km", 9999), x["total_cost"]))
    else:
        processed_offers.sort(key=lambda x: x["total_cost"])

    # Separate like-for-like condition buckets
    condition_groups: Dict[str, List[Dict[str, Any]]] = {}
    for o in processed_offers:
        c = o.get("condition", "Aftermarket")
        if c not in condition_groups:
            condition_groups[c] = []
        condition_groups[c].append(o)

    best_offer = processed_offers[0] if processed_offers else None
    lowest_price = min(o["price"] for o in processed_offers) if processed_offers else 0.0
    lowest_total_cost = min(o["total_cost"] for o in processed_offers) if processed_offers else 0.0

    # Comparative summary text
    if len(processed_offers) == 1:
        summary = "Single verified seller listing available. Multi-seller comparison is currently limited."
    else:
        cheapest_seller = processed_offers[0]["seller_name"]
        price_diff = round(processed_offers[-1]["total_cost"] - processed_offers[0]["total_cost"], 2)
        summary = (
            f"Comparing {len(processed_offers)} verified seller offers. "
            f"Lowest total cost is ${lowest_total_cost} by {cheapest_seller} "
            f"(Save up to ${price_diff} vs highest offer)."
        )

    return {
        "total_offers": len(processed_offers),
        "lowest_price": lowest_price,
        "lowest_total_cost": lowest_total_cost,
        "best_offer": best_offer,
        "condition_groups": condition_groups,
        "sorted_offers": processed_offers,
        "offers": processed_offers,
        "comparison_summary": summary
    }
