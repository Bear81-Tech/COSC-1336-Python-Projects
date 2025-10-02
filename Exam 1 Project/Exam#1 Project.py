# ---------------------------------------------
# Name: Anthony Falsone
# Date: 09 27, 2025
# Project: Exam 1 Project - Rent and Late Payment Calculation
# Status: Completed with Multi-Month Option
# Class: COSC 1336
# ---------------------------------------------
# Project Objectives
# This program calculates and summarizes a tenant’s total monthly payment.
# User provides:
#   - Tenant name
#   - Month and year
#   - Day rent was paid
#   - Usage fees
# Rules:
#   - Days 1–3: No late fee
#   - Days 4–30: $10/day after 3rd
#   - Day > 30: Flat $2,000 fee
# Adds option to repeat calculations for another month.
# ---------------------------------------------

# Constants

MONTHLY_RENT = 2500.00
DAILY_LATE_FEE = 10.00
SEVERE_LATE_FEE = 2000.00

# Project start display

def projectStart():
    print('Exam 1 Project')
    print('Written by: Anthony Falsone')
    print('Date: 09 27, 2025')
    print('-' * 50)
    print('AllyBaba House Rental Information')
    print('-' * 50 + '\n')

# Project end display

def projectEnd():
    print('-' * 50)
    print('End of Exam 1 Project')

# Input validators

def getIntegerData(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            else:
                print('\t\tError: Enter a positive integer greater than 0.')
        except ValueError:
            print('\t\tError Message: Enter numbers ONLY!')

def getFloatData(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value >= 0:
                return value
            else:
                print('\t\tError: Enter a positive value!')
        except ValueError:
            print('\t\tError Message: Enter numbers ONLY!')

def getStringData(prompt):
    return input(prompt)

# Late fee calculation (standard rules)

def calculateLateFees(dayPaid):
    if 1 <= dayPaid <= 3:
        return 0.0, 0
    elif 4 <= dayPaid <= 30:
        daysLate = dayPaid - 3
        return daysLate * DAILY_LATE_FEE, daysLate
    else:
        return SEVERE_LATE_FEE, 30

# Display rental summary

def displaySummary(name, monthYear, dayPaid, usageFees, lateFees, daysLate):
    print('\nRental Summary')
    print(f'--- Rental Transaction for the month of {monthYear} ------')
    print(f'Name of tenant\t{name}')
    print(f'Day the rent is paid\t{dayPaid}')
    print(f'\nDays Late\t{daysLate} days')
    print(f'\nMonthly rent\t${MONTHLY_RENT:,.2f}')
    print(f'Usage fees\t${usageFees:,.2f}')
    print(f'Late fees\t${lateFees:,.2f}')
    totalDue = MONTHLY_RENT + usageFees + lateFees
    print(f'\nTotal Due for {monthYear}\t${totalDue:,.2f}')
    print(f'Days Late (final summary)\t{daysLate} days\n')

# Ask user if they want to run again

def runAgain():
    while True:
        choice = input("Would you like to calculate for another month? (Y/N): ").strip().lower()
        if choice in ['y', 'yes']:
            return True
        elif choice in ['n', 'no']:
            return False
        else:
            print("Please enter Y or N.")

# Main

def main():
    projectStart()

    while True:
        # Input
        name = getStringData('Name of tenant: ')
        monthYear = getStringData('Enter the month and year: ')
        dayPaid = getIntegerData('Enter day of the month: ')
        usageFees = getFloatData('Enter usage fees: ')

        # Process
        lateFees, daysLate = calculateLateFees(dayPaid)

        # Output
        displaySummary(name, monthYear, dayPaid, usageFees, lateFees, daysLate)

        # Check if user wants another run
        if not runAgain():
            break

    projectEnd()

# Run program

if __name__ == '__main__':
    main()
