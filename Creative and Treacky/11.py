# Check for Prime Number
# Write a function that takes an integer and returns True if it is a prime number, and False otherwise.

import math

def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(math.isqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

# Example usage
num = 29
print(f"Is {num} prime? {is_prime(num)}")
