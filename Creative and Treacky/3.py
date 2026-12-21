# Take day an month and check if it forms a valid calendar date (ignoring leap years).

def is_valid_date(day, month):
    # Maximum days in each month (non-leap year)
    days_in_month = {
        1: 31, 2: 28, 3: 31, 4: 30,
        5: 31, 6: 30, 7: 31, 8: 31,
        9: 30, 10: 31, 11: 30, 12: 31
    }
    
    # Check if month is 1-12 and day is within the valid range for that month
    if month in days_in_month and 1 <= day <= days_in_month[month]:
        return True
    return False

# Example usage:
day = int(input("Enter day: "))
month = int(input("Enter month: "))

if is_valid_date(day, month):
    print("Valid date")
else:
    print("Invalid date")
