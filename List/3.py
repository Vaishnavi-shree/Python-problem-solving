# Take three numbers and print the median value (neither maximum nor minimum).
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))

numbers = sorted([a, b, c])
print("The median value is:", numbers[1])
