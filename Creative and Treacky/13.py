# Generate the Fibonacci Series
# Print the first n terms of the Fibonacci sequence (where each number is the sum of the two preceding ones: 0, 1, 1, 2, 3, 5...).
n = int(input("How many terms? "))
a, b = 0, 1

for _ in range(n):
    print(a, end=" ")
    a, b = b, a + b
