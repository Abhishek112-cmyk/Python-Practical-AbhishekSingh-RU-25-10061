# Name: Abhishek Singh
# Roll Number: RU-25-10061
# Unit: Unit 2 - Python Collections, Modules & Functions
# Question: 2.1 (Helper Module) - billing_utils.py for Retail Inventory & Billing System

PROMOTIONAL_CODES = {"P101", "P103", "P105"}
PROMOTIONAL_CATEGORIES = {"Electronics", "Stationery", "Accessories"}
GST_RATE = 0.18  # 18% GST


def get_initial_inventory() -> dict:
    """Return initial store inventory as nested dictionaries: code -> {name, price, stock, category}."""
    return {
        "P101": {"name": "Wireless Mouse", "price": 799.00, "stock": 15, "category": "Electronics"},
        "P102": {"name": "USB-C Hub", "price": 1499.00, "stock": 10, "category": "Electronics"},
        "P103": {"name": "Engineering Notebook", "price": 180.00, "stock": 40, "category": "Stationery"},
        "P104": {"name": "Python Reference Book", "price": 650.00, "stock": 12, "category": "Books"},
        "P105": {"name": "Laptop Sleeve", "price": 950.00, "stock": 18, "category": "Accessories"},
    }


def add_item_to_cart(inventory: dict, cart: list, code: str, qty: int) -> tuple[bool, str]:
    """Validate stock, deduct inventory, and append or update item in the cart list."""
    code = code.upper().strip()
    if code not in inventory:
        return False, f"Product code '{code}' not found in inventory."
    if qty <= 0:
        return False, "Quantity must be greater than zero."

    product = inventory[code]
    if qty > product["stock"]:
        return False, f"Insufficient stock for {product['name']} (Available: {product['stock']})."

    product["stock"] -= qty
    for entry in cart:
        if entry["code"] == code:
            entry["qty"] += qty
            return True, f"Updated {product['name']} quantity to {entry['qty']} in cart."

    cart.append({
        "code": code,
        "name": product["name"],
        "price": product["price"],
        "qty": qty,
        "category": product["category"],
    })
    return True, f"Added {qty} x {product['name']} to cart."


def analyze_cart_sets(cart: list) -> dict:
    """Use set operations to compare purchased items/categories against promotional sets."""
    purchased_categories = {item["category"] for item in cart}
    purchased_codes = {item["code"] for item in cart}

    return {
        "purchased_categories": purchased_categories,
        "matched_promo_codes": purchased_codes & PROMOTIONAL_CODES,          # Intersection
        "matched_promo_categories": purchased_categories & PROMOTIONAL_CATEGORIES,
        "missed_promo_categories": PROMOTIONAL_CATEGORIES - purchased_categories,  # Difference
        "all_relevant_categories": purchased_categories | PROMOTIONAL_CATEGORIES,  # Union
    }


def calculate_tiered_discount(subtotal: float, promo_matches: int) -> tuple[float, str]:
    """Compute tiered discount amount and tier description."""
    if subtotal >= 5000.0:
        rate, label = 0.15, "15% Platinum Tier (>= 5000)"
    elif subtotal >= 2000.0:
        rate, label = 0.10, "10% Gold Tier (>= 2000)"
    elif subtotal >= 1000.0:
        rate, label = 0.05, "5% Silver Tier (>= 1000)"
    else:
        rate, label = 0.00, "0% Standard Tier (< 1000)"

    promo_bonus = 0.02 if promo_matches >= 2 else 0.0
    total_rate = rate + promo_bonus
    if promo_bonus > 0:
        label += " + 2% Multi-Promo Bonus"

    return subtotal * total_rate, label
