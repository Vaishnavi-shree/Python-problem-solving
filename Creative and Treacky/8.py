# Find the Second Largest Number in a List
# Question: Given a list of integers, find the second largest unique number without using the built-in .sort() method.

numbers = [12, 35, 1, 10, 34, 1, 35]

largest = second_largest = float('-inf')

for n in numbers:
    if n > largest:
        second_largest = largest
        largest = n
    elif n > second_largest and n != largest:
        second_largest = n

if second_largest == float('-inf'):
    print("No second largest number exists.")
else:
    print(f"Second largest number: {second_largest}")
