# Check if a Number is a Palindrome
num = int(input("Enter a number: "))
# Convert to string and compare with its reverse
num_str = str(abs(num))

if num_str == num_str[::-1]:
    print(f"{num} is a palindrome.")
else:
    print(f"{num} is not a palindrome.")

