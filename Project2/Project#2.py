# ---------------------------------------------
# Name: Anthony Falsone
# Date: Sep 09, 2025
# Project: Project 2
# Status: Complete
# Class: COSC 1336
# ---------------------------------------------
# Project Objectives
# Calculate the total revenue generated from movie ticket sales and
# determine how the revenue is distributed between the theater and
# the movie distributor.
# ---------------------------------------------

# This function will display the start of the project
def projectStart():
    print('Start of Project 2')
    print('Written by:Anthony Falsone ')
    print('Date:9-09-2025 ')
    print('-' * 50 + '\n')
    print('\tDistribution of revenues for a Movie Theatre')
    print('-' * 50 + '\n')

# This function will display the start of the project
def projectEnd():
    print('-' * 50 + '\n')
    print('End of Project 2')

# This function will return an integer input from the user
def getIntegerData(prompt):
    value = int(input(prompt))
    return value

# This function will return a float input from the user
def getFloatData(prompt):
    value = float(input(prompt))
    return value

# This function will return a string input from the user
def getStringData(prompt):
    value = input(prompt)
    return value

def main(): 
    # Calls function to display the start of project
    projectStart()

    # Below we start writing out code
    #Prompt user for input

    movie_name = getStringData("Name of movie: ")

    child_tickets = getIntegerData("Enter number of child tickets sold: ")

    adult_tickets = getIntegerData("Enter number of adult tickets sold: ")

    senior_tickets = getIntegerData("Enter number of senior tickets sold: ")

    #Ticket prices
    child_price = 6.00
    adult_price = 10.00
    senior_price = 8.00

    #Calculations
    total_tickets = child_tickets + adult_tickets + senior_tickets

    gross_revenue = (child_tickets * child_price) + (adult_tickets * adult_price) + (senior_tickets * senior_price)

    theater_share = gross_revenue * 0.80

    distributor_share = gross_revenue * 0.20
    
    #Print output summary
    print('-' * 50 + '\n')

    print('\tSummary : Movie Income Distribution')

    print('-' * 50 + '\n')

    print(f"Movie Name: {movie_name}")

    print(f"Total tickets sold: {total_tickets}")

    print(f"Gross revenue: ${gross_revenue:,.2f}")

    print(f"Theater keeps: ${theater_share:,.2f}")

    print(f"Distributor receives: ${distributor_share:,.2f}")

    print('-' * 50 + '\n')

    # Calls function to display the start of project
    projectEnd()
      
main() # calling the function main()


