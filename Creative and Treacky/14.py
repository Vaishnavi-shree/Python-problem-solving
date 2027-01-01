# Remove Duplicates from a List (Preserving Order)
# Given a list with duplicate values, return a new list with only unique elements while keeping their original order.

items = [3, 1, 2, 3, 4, 1, 5, 2]
unique_items = []

for item in items:
    if item not in unique_items:
        unique_items.append(item)

print(unique_items)  # [3, 1, 2, 4, 5]
