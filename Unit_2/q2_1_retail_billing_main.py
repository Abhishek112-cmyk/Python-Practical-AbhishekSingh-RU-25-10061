# Name: Abhishek Singh
# Roll Number: RU-25-10061
# Unit: Unit 2 - Python Collections, Modules & Functions
# Question: 2.1 - Modular Retail Inventory & Billing System (Main Driver)

import math
import sys
from datetime import datetime
from pathlib import Path

# Ensure sibling custom module billing_utils is importable from any working directory
sys.path.insert(0, str(Path(__file__).resolve().parent))
import billing_utils


def display_inventory(inventory: dict) -> None:
    print("\n" + "-" * 68)
    print(f"{'Code':<8} {'Product Name':<24} {'Category':<15} {'Price (INR)':>11} {'Stock':>7}")
    print("-" * 68)
    for code, info in inventory.items():
        promo_tag = "*" if code in billing_utils.PROMOTIONAL_CODES else " "
        print(
            f"{code + promo_tag:<8} {info['name']:<24} {info['category']:<15} "
            f"{info['price']:>11.2f} {info['stock']:>7}"
        )
    print("-" * 68)
    print("  (* indicates promotional product)")


def print_invoice(cart: list) -> None:
    if not cart:
        print("  [Notice] Cart is empty. Add items before generating an invoice.")
        return

    line_totals = [item["price"] * item["qty"] for item in cart]
    subtotal = math.fsum(line_totals)
    set_report = billing_utils.analyze_cart_sets(cart)
    discount_amt, tier_label = billing_utils.calculate_tiered_discount(
        subtotal, len(set_report["matched_promo_codes"])
    )
    taxable_amount = subtotal - discount_amt
    gst_amount = taxable_amount * billing_utils.GST_RATE
    exact_total = taxable_amount + gst_amount
    payable_rounded = math.ceil(exact_total)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print("\n" + "=" * 72)
    print("                    SMART RETAIL STORE - TAX INVOICE")
    print(f"  Timestamp: {timestamp}")
    print("=" * 72)
    print(f"{'Code':<7} {'Item':<24} {'Category':<14} {'Qty':>4} {'Rate':>9} {'Amount':>10}")
    print("-" * 72)
    for item in cart:
        amt = item["price"] * item["qty"]
        print(
            f"{item['code']:<7} {item['name']:<24} {item['category']:<14} "
            f"{item['qty']:>4} {item['price']:>9.2f} {amt:>10.2f}"
        )
    print("-" * 72)
    print(f"  Unique Purchased Categories : {sorted(set_report['purchased_categories'])}")
    print(f"  Promotional Items Purchased : {sorted(set_report['matched_promo_codes']) or 'None'}")
    print(f"  Promo Categories Matched    : {sorted(set_report['matched_promo_categories']) or 'None'}")
    print(f"  Unclaimed Promo Categories  : {sorted(set_report['missed_promo_categories']) or 'None'}")
    print("-" * 72)
    print(f"  Subtotal                    : INR {subtotal:>10.2f}")
    print(f"  Discount ({tier_label}): -INR {discount_amt:>9.2f}")
    print(f"  Taxable Amount              : INR {taxable_amount:>10.2f}")
    print(f"  GST (18%)                   : INR {gst_amount:>10.2f}")
    print(f"  Exact Grand Total           : INR {exact_total:>10.2f}")
    print(f"  Net Payable (math.ceil)     : INR {payable_rounded:>10.2f}")
    print("=" * 72)


def main() -> None:
    inventory = billing_utils.get_initial_inventory()
    cart = []

    print("=== MODULAR RETAIL INVENTORY & BILLING SYSTEM (Q2.1) ===")
    while True:
        print("\nMenu:")
        print("  1. View Store Inventory")
        print("  2. Add Item to Cart")
        print("  3. View Set Analytics (Categories & Promotions)")
        print("  4. Checkout & Print Timestamped Invoice")
        print("  5. Exit")

        choice = input("Select option (1-5): ").strip()
        if choice == "1":
            display_inventory(inventory)
        elif choice == "2":
            code = input("  Enter Product Code (e.g., P101): ").strip()
            try:
                qty = int(input("  Enter Quantity: ").strip())
            except ValueError:
                print("  [Invalid] Quantity must be an integer.")
                continue
            ok, msg = billing_utils.add_item_to_cart(inventory, cart, code, qty)
            print(f"  [{'OK' if ok else 'Error'}] {msg}")
        elif choice == "3":
            if not cart:
                print("  [Notice] Cart is currently empty.")
                continue
            report = billing_utils.analyze_cart_sets(cart)
            print(f"  Purchased Categories (Set)      : {report['purchased_categories']}")
            print(f"  Matched Promo Codes (&)         : {report['matched_promo_codes']}")
            print(f"  Matched Promo Categories (&)    : {report['matched_promo_categories']}")
            print(f"  Remaining Promo Categories (-)  : {report['missed_promo_categories']}")
            print(f"  Combined Categories Union (|)   : {report['all_relevant_categories']}")
        elif choice == "4":
            print_invoice(cart)
        elif choice == "5":
            print("Thank you for using the Retail Billing System!")
            break
        else:
            print("  [Invalid] Choose an option between 1 and 5.")


if __name__ == "__main__":
    main()
