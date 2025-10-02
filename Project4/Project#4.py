# ---------------------------------------------
# Name: Anthony Falsone
# Date: 09 27, 2025
# Project: Project 4
# Status: Completed
# Class: COSC 1336
# ---------------------------------------------
# Project Objectives
# Prompts the user to enter a positive integer.
# Validates the input to ensure the number is greater than zero.
# Generates all odd integers from 1 up to and including the user entry.
# Calculates the sum of those odd integers.
# Displays both the list of odd integers and their sum in a formatted output.
# Includes summary and clear start/end of project messages.
# Adds option to repeat or end program.
# ---------------------------------------------

#Function Logic

# Display project start

def projectStart():
    print('Project 4')
    print('Written by: Anthony Falsone')
    print('Date: 09 27, 2025')
    print('-' * 50)

# Display project end

def projectEnd():
    print('-' * 50)
    print('End of Project 4')

# Get a validated positive integer from the user

def getIntegerData(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            else:
                print('\t\tError: Enter a positive integer greater than 0.')
        except ValueError:
            print('\t\tError: Enter numbers ONLY!')

# Generate all odd numbers up to and including n

def getOddNumbers(n):
    return [num for num in range(1, n + 1) if num % 2 == 1]

# Calculate the sum of a list of numbers

def calculateSum(numbers):
    return sum(numbers)

# Display formatted results

def displaySummary(numbers, total, user_input):
    print('-' * 80)
    print('Summary: Sum of Positive Odd Integers')
    print('-' * 80)
    print('\nThe numbers are')
    for num in numbers:
        print(num)
    print(f'\nThe sum of odd integers between 1 and {user_input} is {total}')
    print('-' * 80)

# Ask user if they want to run again

def runAgain():
    while True:
        choice = input("\nWould you like to run another set? (Y/N): ").strip().lower()
        if choice in ['y', 'yes']:
            return True
        elif choice in ['n', 'no']:
            return False
        else:
            print("Please enter Y or N.")

# Main project

def main():
    projectStart()

    while True:
        # Input: get a positive integer
        user_input = getIntegerData(' Enter a positive integer: ')

        # Process: odd numbers + sum
        odd_numbers = getOddNumbers(user_input)
        total = calculateSum(odd_numbers)

        # Output: formatted summary
        displaySummary(odd_numbers, total, user_input)

        # Check if user wants to run again
        if not runAgain():
            break

    projectEnd()

# Run program

if __name__ == '__main__':
    main()
