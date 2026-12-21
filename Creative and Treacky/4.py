# Take times (hours and minutes) and print the smaller angle between the hour and minute hands.

def calculate_clock_angle(hours, minutes):
    # Convert 24-hour format to 12-hour format
    hours = hours % 12
    
    # Calculate angles from 12 o'clock
    # Minute hand moves 6 degrees per minute (360 / 60)
    minute_angle = minutes * 6
    
    # Hour hand moves 30 degrees per hour (360 / 12) + 0.5 degrees per minute
    hour_angle = (hours * 30) + (minutes * 0.5)
    
    # Find the absolute difference between the two angles
    angle = abs(hour_angle - minute_angle)
    
    # Return the smaller angle (cannot exceed 180 degrees)
    return min(angle, 360 - angle)

# Get user input
h = int(input("Enter hours: "))
m = int(input("Enter minutes: "))

# Validate input and print result
if 0 <= h <= 23 and 0 <= m <= 59:
    result = calculate_clock_angle(h, m)
    print(f"The smaller angle is {result}°")
else:
    print("Invalid time entered.")
