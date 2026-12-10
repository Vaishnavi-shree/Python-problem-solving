# Take two numbers and check if both are positive and their sum is less than 100.

# Take two numbers as input from the user
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

# Check if both are positive AND their sum is less than 100
if num1 > 0 and num2 > 0 and (num1 + num2) < 100:
    print("True: Both numbers are positive and their sum is less than 100.")
else:
    print("False: One or both conditions were not met.")
