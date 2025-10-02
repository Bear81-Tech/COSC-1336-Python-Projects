# ---------------------------------------------
# Name: Anthony Falsone
# Date: 10 02, 2025
# Project: Project 5
# Status: Completed
# Class: COSC 1336
# ---------------------------------------------
# Project Objectives
# Prompts the user to enter a vehicle speed (mph) and number of travel hours.
# Validates inputs: speed > 0 and ≤ 100 mph, hours > 0 and ≤ 10.
# Allows option to:
#   (1) Keep constant speed for all hours
#   (2) Enter a new speed for each hour
# Calculates distance traveled for each hour.
# Displays results in a formatted table with:
#   - Hour
#   - Distance traveled (miles)
#   - Feet per second (fps)
#   - Total feet traveled
# Includes summary and clear start/end project messages.
# ---------------------------------------------

# Display project start
def projectStart():
    print('Project 5')
    print('Written by: Anthony Falsone')
    print('Date: 10 02, 2025')
    print('-' * 60)

# Display project end
def projectEnd():
    print('-' * 60)
    print('End of Project 5')

# Get a validated positive integer with upper bound
def getIntegerData(prompt, max_value):
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                print('\t\tError: Enter a positive integer greater than 0.')
            elif value > max_value:
                print(f'\t\tError: Entry cannot exceed {max_value}. Try again.')
            else:
                return value
        except ValueError:
            print('\t\tError: Enter numbers ONLY!')

# Convert mph to feet per second
def mphToFps(speed):
    return speed * 5280 / 3600  # 1 mile = 5280 ft, 1 hr = 3600 sec

# Display formatted summary
def displaySummary(speeds, distances):
    print('-' * 80)
    print('Summary: Distance Traveled')
    print('-' * 80)
    print(f"{'Hour':<10}{'Speed (mph)':<15}{'Distance (miles)':<20}{'Feet/sec':<15}{'Total Feet':<15}")
    print('-' * 80)

    for i, (spd, dist_miles) in enumerate(zip(speeds, distances), start=1):
        fps = mphToFps(spd)
        dist_feet = dist_miles * 5280
        print(f"{i:<10}{spd:<15}{dist_miles:<20}{fps:<15.2f}{dist_feet:<15.2f}")

    print('-' * 80)

# Main project
def main():
    projectStart()

    # Input hours
    hours = getIntegerData('Enter the number of hours traveled (max 10): ', 10)

    # Ask option
    while True:
        mode = input("Do you want constant speed (C) or enter new speed each hour (V)? ").strip().lower()
        if mode in ['c', 'constant']:
            # One speed for all hours
            speed = getIntegerData('Enter the speed of the vehicle (mph, max 100): ', 100)
            speeds = [speed] * hours
            break
        elif mode in ['v', 'variable']:
            # Different speeds for each hour
            speeds = []
            for h in range(1, hours + 1):
                s = getIntegerData(f'Enter speed for hour {h} (mph, max 100): ', 100)
                speeds.append(s)
            break
        else:
            print("Invalid choice. Enter 'C' for constant or 'V' for variable.")

    # Process: calculate cumulative distances
    distances = []
    total_miles = 0
    for spd in speeds:
        total_miles += spd  # since 1 hour intervals
        distances.append(total_miles)

    # Output
    displaySummary(speeds, distances)

    projectEnd()

# Run program
if __name__ == '__main__':
    main()
