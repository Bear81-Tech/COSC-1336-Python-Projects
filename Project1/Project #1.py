# ---------------------------------------------
# Name: Anthony Falsone
# Date: 09, 05, 2025
# Project: Project 1
# Status: Complete
# Class: COSC 1336
# ---------------------------------------------
# Project Objectives
# Display printed fields for instructor input, prompt user to input
# course name, student name, four exam scores.
# Will calculate the total of all exams and divide by exam number
# to determine student grade for the course.
# Prints grade summary with student and course name.
# ---------------------------------------------

#Defines primary function to be run with user input for fields.
def main(): 
    # Project start
    print('')

    #Introduction to project with project number and my name displayed.
    print ('Project #1')
    print ('Written by: Anthony Falsone')

    #Printed dashes to act as section dividers
    print('-' * 75 + '\n')

    #Input sections for user entry.

    #Input section for both the name of course and student name.
    Nameofcourse = input('Name of course:')
    Studentname = input('Student Name:')

    #Exam score value inputs.
    Exam1 = int(input('Enter Exam 1 score:'))
    Exam2 = int(input('Enter Exam 2 score:'))
    Exam3 = int(input('Enter Exam 3 score:'))
    Exam4 = int(input ('Enter Exam 4 score:'))

    #Calulates total value of exams based off user entered data.
    Examtotalvalue = Exam1 + Exam2 + Exam3 + Exam4

    #Divides total valye by the number of grades to determine average.
    average = Examtotalvalue / 4

    print('-' * 75 + '\n')

    #Prints divider section between instructor input and outputted total.
    print('Grade Summary')

    print('-' * 75 + '\n')

    #Prints the inputted valued for student name and course along with the average.
    print (f'{Studentname}\'s grade average is: {average} in the following course: {Nameofcourse}')

    # Project end
    print('\n' + '-' * 75)
    print('\nEnd of Project 1')
      
main() # Calling the function main().


