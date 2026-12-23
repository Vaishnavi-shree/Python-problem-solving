# Take Three numbers and check if they are in arithmetic progression.

# Take three numbers as input
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))

# Check for arithmetic progression
if (b - a) == (c - b):
    print("The numbers are in Arithmetic Progression.")
else:
    print("The numbers are NOT in Arithmetic Progression.")
