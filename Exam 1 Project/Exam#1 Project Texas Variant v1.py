# ---------------------------------------------
# Name: Anthony Falsone
# Date: 09 26, 2025
# Project: Exam 1 Project - Rent and Late Payment Calculation
# Status: Texas Law + Original Predefined Rules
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
#   Option 1 (Texas Law):
#       - 2-day grace period (fees start on day 4)
#       - $10/day late fee
#       - Maximum late fee: 12% of rent (4 units or less), 10% of rent (more than 4 units)
#   Option 2 (Predefined Rule from Original Project):
#       - Days 1–3: No late fee
#       - Days 4–30: $10/day after the 3rd
#       - Day > 30: Flat $2,000 fee
# Landlord may choose default monthly rent or input custom rent.
# Adds option to repeat calculations for another month.
# ---------------------------------------------

# Constants
DEFAULT_MONTHLY_RENT = 2500.00
DAILY_LATE_FEE = 10.00
SEVERE_LATE_FEE = 2000.00

# Project start display
def projectStart():
    print('Exam 1 Project')
    print('Written by: Anthony Falsone')
    print('Date: 09 26, 2025')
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

# Late fee calculation (Texas law)
def calculateLateFees_Texas(dayPaid, monthlyRent, units):
    if dayPaid <= 3:  # 2-day grace period
        return 0.0, 0
    daysLate = dayPaid - 3
    lateFee = daysLate * DAILY_LATE_FEE
    # Cap according to Texas law
    cap = monthlyRent * (0.12 if units <= 4 else 0.10)
    if lateFee > cap:
        lateFee = cap
    return lateFee, daysLate

# Late fee calculation (Predefined: original rules)
def calculateLateFees_Predefined(dayPaid):
    if 1 <= dayPaid <= 3:
        return 0.0, 0
    elif 4 <= dayPaid <= 30:
        daysLate = dayPaid - 3
        return daysLate * DAILY_LATE_FEE, daysLate
    else:
        return SEVERE_LATE_FEE, 30

# Display rental summary
def displaySummary(name, monthYear, dayPaid, usageFees, lateFees, daysLate, monthlyRent, ruleUsed):
    print('\nRental Summary')
    print(f'--- Rental Transaction for the month of {monthYear} ------')
    print(f'Rule Applied\t{ruleUsed}')
    print(f'Name of tenant\t{name}')
    print(f'Day the rent is paid\t{dayPaid}')
    print(f'\nDays Late\t{daysLate} days')
    print(f'\nMonthly rent\t${monthlyRent:,.2f}')
    print(f'Usage fees\t${usageFees:,.2f}')
    print(f'Late fees\t${lateFees:,.2f}')
    totalDue = monthlyRent + usageFees + lateFees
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
        # Landlord chooses rent setup
        print("Do you want to use the default monthly rent ($2,500.00)?")
        choice = input("Enter Y for default or N to input custom rent: ").strip().lower()
        if choice in ['y', 'yes']:
            monthlyRent = DEFAULT_MONTHLY_RENT
        else:
            monthlyRent = getFloatData("Enter custom monthly rent: $")

        # Choose late fee rule
        print("\nChoose a late fee rule:")
        print("1. Texas Law (2-day grace, % cap)")
        print("2. Predefined Rule (Days 1–3 no fee, $10/day up to 30, $2,000 flat if >30 days)")
        ruleChoice = getIntegerData("Enter option (1-2): ")

        # Ask units only if Texas law is selected
        units = 4
        if ruleChoice == 1:
            units = getIntegerData("Enter number of rental units in property: ")

        # Input
        name = getStringData('Name of tenant: ')
        monthYear = getStringData('Enter the month and year: ')
        dayPaid = getIntegerData('Enter day of the month rent was paid: ')
        usageFees = getFloatData('Enter usage fees: $')

        # Process
        if ruleChoice == 1:
            lateFees, daysLate = calculateLateFees_Texas(dayPaid, monthlyRent, units)
            ruleUsed = "Texas Law"
        else:
            lateFees, daysLate = calculateLateFees_Predefined(dayPaid)
            ruleUsed = "Predefined (Original $10/day & $2000 flat fee)"

        # Output
        displaySummary(name, monthYear, dayPaid, usageFees, lateFees, daysLate, monthlyRent, ruleUsed)

        # Check if user wants another run
        if not runAgain():
            break

    projectEnd()

# Run program
if __name__ == '__main__':
    main()

