# Take a password string and check basic rules (length ≥ 8 and contains at least one digit).

def is_valid_password(password: str) -> bool:
    has_min_length = len(password) >= 8
    has_digit = any(char.isdigit() for char in password)
    return has_min_length and has_digit

# Example usage:
pwd = input("Enter a password: ")

if is_valid_password(pwd):
    print("Valid password!")
else:
    print("Invalid: Password must be at least 8 characters long and contain at least one digit.")
