# Check for an Armstrong Number
# Check if a number is an Armstrong number (a number equal to the sum of its digits each raised to the power of the total number of digits—for example, 153 = 1^3 + 5^3 + 3^3).

num = int(input("Enter a number: "))
digits = str(num)
power = len(digits)

total = sum(int(d) ** power for d in digits)

if total == num:
    print(f"{num} is an Armstrong number.")
else:
    print(f"{num} is not an Armstrong number.")
