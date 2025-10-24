def calculate_item_total(quantity, unit_price):
    return round(quantity * unit_price, 2)

def apply_bulk_discount(total, quantity):
    if quantity >= 10:
        discount = total * 10 / 100
    elif quantity >= 5:
        discount = total * 5 / 100
    else:
        discount = 0
    return discount

def calculate_tax(subtotal, tax_rate):
    return round(subtotal * tax_rate / 100, 2)

def is_eligible_for_free_shipping(subtotal):
    return subtotal >= 50

def process_order(item_name, quantity, unit_price, tax_rate):
    print("SHOPPING CART CALCULATOR")
    print("=" * 40)
    
    item_total = calculate_item_total(quantity, unit_price)
    discount = apply_bulk_discount(item_total, quantity)
    subtotal = item_total - discount
    tax = calculate_tax(subtotal, tax_rate)
    final_total = subtotal + tax
    
    print(f"Order Receipt for: {item_name}")
    print(f"   Quantity: {quantity} @ ${unit_price} each")
    print(f"   Item Total: ${item_total}")
    print(f"   Bulk Discount: -${discount}")
    print(f"   Subtotal: ${subtotal}")
    print(f"   Tax ({tax_rate}%): ${tax}")
    print(f"   Final Total: ${final_total}")
    
    if is_eligible_for_free_shipping(subtotal):
        print("Free Shipping Applied!")
    else:
        print(f"Spend ${50 - subtotal:.2f} more for free shipping.")

print(process_order("Notebooks", 12, 3.50, 8))
