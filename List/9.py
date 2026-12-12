# Take electricity units consumed and calculate the bill as per slabs (using if-else).

# Input electricity units consumed
units = float(input("Enter the electricity units consumed: "))

bill = 0.0

if units < 0:
    print("Invalid input! Units cannot be negative.")
else:
    # Slab calculation
    if units <= 100:
        bill = units * 3.0
    elif units <= 200:
        bill = (100 * 3.0) + (units - 100) * 5.0
    elif units <= 300:
        bill = (100 * 3.0) + (100 * 5.0) + (units - 200) * 7.0
    else:
        bill = (100 * 3.0) + (100 * 5.0) + (100 * 7.0) + (units - 300) * 10.0

    # Optional: Add a fixed meter charge (e.g., ₹50)
    fixed_charge = 50.0
    total_bill = bill + fixed_charge

    print(f"Energy Charges: ₹{bill:.2f}")
    print(f"Fixed Charge:   ₹{fixed_charge:.2f}")
    print(f"Total Bill:     ₹{total_bill:.2f}")
