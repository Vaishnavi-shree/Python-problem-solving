# Take a weekday number (1–7) and determine if it is a weekday or weekend.

day = int(input("Enter a day number (1-7): "))

if 1 <= day <= 5:
    print("Weekday")
elif day in (6, 7):
    print("Weekend")
else:
    print("Invalid input! Please enter a number between 1 and 7.")
