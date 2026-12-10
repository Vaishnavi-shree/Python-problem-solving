# Take income and age, and check if eligible for tax (age > 18 and income > 5 L).

# Get user input
age = int(input("Enter your age: "))
income = float(input("Enter your annual income (in ₹): "))

# Check eligibility (age > 18 and income > 5 Lakhs)
if age > 18 and income > 500000:
    print("You are eligible to pay tax.")
else:
    print("You are not eligible to pay tax.")
