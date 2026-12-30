# Check if Two Strings are Anagrams
# Write a function to check if two strings are anagrams (contain the exact same characters in the same frequency, ignoring spaces and case).
def are_anagrams(s1, s2):
    clean_s1 = s1.replace(" ", "").lower()
    clean_s2 = s2.replace(" ", "").lower()
    return sorted(clean_s1) == sorted(clean_s2)

# Example usage
print(are_anagrams("Listen", "Silent"))  # True
print(are_anagrams("Hello", "World"))    # False
