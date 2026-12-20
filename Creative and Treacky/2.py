# Take three numbers and check if they can form a Pythagorean triplet.

def is_pythagorean_triplet(a, b, c):
    # Ensure all three are positive integers (standard definition of a Pythagorean triplet)
    if min(a, b, c) <= 0:
        return False

    x, y, z = sorted([a, b, c])  # z is the largest (potential hypotenuse)
    return x * x + y * y == z * z


# Take three numbers from the user
nums = [int(input(f"Enter number {i + 1}: ")) for i in range(3)]
a, b, c = nums

if is_pythagorean_triplet(a, b, c):
    print(f"{a}, {b}, and {c} form a Pythagorean triplet.")
else:
    print(f"{a}, {b}, and {c} do NOT form a Pythagorean triplet.")
