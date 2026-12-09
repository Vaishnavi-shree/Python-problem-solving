# Take a character and check if it is a letter, a digit, or neither.

ch = input("Enter a character: ")

if len(ch) != 1:
    print("Please enter a single character.")
elif ch.isalpha():
    print("Letter")
elif ch.isdigit():
    print("Digit")
else:
    print("Neither")
