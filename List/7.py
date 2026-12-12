# Take a single digit (0–9) and print its word form (“Zero” to “Nine”).

words = ["Zero", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine"]

digit = int(input("Enter a single digit (0-9): "))

if 0 <= digit <= 9:
    print(words[digit])
else:
    print("Invalid input! Please enter a single digit between 0 and 9.")
