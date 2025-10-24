price_total = 0.0

print(
    "=== Streaming Movie Rental System ===\n"
    "Enter rental period: 24hour, 48hour, or weekly\n"
    "Type 'done' when finished selecting movies\n"
)

while True:
    user = input("Enter rental period: ").lower()

    if user == "done":
        print("\n=== Rental Summary ===")
        print(f"Subtotal: ${price_total:.2f}")
        if price_total >= 25.00:
            print("Binge Watcher Discount: -$3.50")
            final_total = price_total - 3.5
        else:
            print("Binge Watcher Discount: No discount")
            final_total = price_total
        print(f"Final Total: ${final_total:.2f}")
        print("Thank you for your rental!")
        break

    elif user == "24hour":
        price = 3.99
        price_total += price
        print(f"Price: ${price:.2f}")
        print(f"Current total: ${price_total:.2f}\n")

    elif user == "48hour":
        price = 5.99
        price_total += price
        print(f"Price: ${price:.2f}")
        print(f"Current total: ${price_total:.2f}\n")

    elif user == "weekly":
        price = 8.99
        price_total += price
        print(f"Price: ${price:.2f}")
        print(f"Current total: ${price_total:.2f}\n")

    else:
        print("Invalid input!")
