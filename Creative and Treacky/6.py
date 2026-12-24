# Take three numbers and check if they are in geometric progression.

import math

# Take three numbers as input from the user
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))

# Check for Geometric Progression
# Note: In a strict GP, terms cannot be zero (e.g., 0, 0, 5 satisfies b^2 == a*c but isn't a valid GP)
if a != 0 and b != 0 and math.isclose(b**2, a * c):
  print(f"Yes, {a}, {b}, and {c} are in Geometric Progression.")
else:
  print(f"No, {a}, {b}, and {c} are not in Geometric Progression.")

