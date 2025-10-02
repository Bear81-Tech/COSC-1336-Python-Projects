# ---------------------------------------------
# Name: Anthony Falsone
# Date: 09 20, 2025
# Project: Project 3 
# Status: Completed
# Class: COSC 1336
# ---------------------------------------------
# Project Objectives
# Prompts the user to enter the number of checks written during
# the past month or months.
# Calculates the total bank fees for the each month based on the input.
# Displays the total monthly fees.
# Includes summary of total amount of fees.
# ---------------------------------------------

#Module Import
from datetime import datetime

# Utility Functions: Start, End, Prompts for integer and string input as well
# as a print function.

def projectStart():
    today = datetime.now().strftime('%d %B, %Y')
    print('Project #3')
    print('Written by: Antbony Falsone')
    print(f'Date: {today}')
    print('-' * 47)
    print('Bank Teller’s Entry')
    print('-' * 80)

def projectEnd():
    print('-' * 80)
    print('End of Project 3')

#Prompt the user for integer(month) input.
def getIntegerData(prompt):
    return int(input(prompt))

#Prompt the user for string(number of checks) input.
def getStringData(prompt):
    return input(prompt)

#Bank Fee Logic
#Return total monthly bank fee given checks written.
def calculateFees(checks_written):
    
    monthly_fee = 10.00

    if checks_written < 20:
        per_check = 0.05
    elif checks_written <= 39:
        per_check = 0.08
    elif checks_written <= 59:
        per_check = 0.06
    else:
        per_check = 0.04

    return monthly_fee + (checks_written * per_check)

#Print a summary for all months and total
def displaySummary(results):
   
    today = datetime.now().strftime('%d %B, %Y')

    print('-' * 80)
    print('Summary: Bank')
    print('-' * 80)

    grand_total = 0.0
    for entry in results:
        month = entry['month']
        checks = entry['checks']
        fee = entry['fee']
        grand_total += fee
        print(f' Month of statement: {month}')
        print(f'   For writing {checks} checks, the bank fee is ${fee:.2f}')
        print('-' * 40)

    print(f' Total bank fees for all months: ${grand_total:.2f} as of {today}')

# Main Program
def main():
    projectStart()

    results = []
    while True:
        month = getStringData('Enter the month (or \'done\' to finish): ')
        if month.lower() == 'done':
            break

        checks = getIntegerData(f'Enter the number of checks written in {month}: ')

        if checks < 0:
            print('Error: Number of checks cannot be negative. No calculation performed.')
        else:
            total_fee = calculateFees(checks)
            results.append({'month': month, 'checks': checks, 'fee': total_fee})

    if results:
        displaySummary(results)

    projectEnd()

# Run program
if __name__ == '__main__':
    main()

