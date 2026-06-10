#==========================================================================================================
# Program name: Lab 7                    Author: Jamie Cantu                                              |
# Date Written: Oct. 20, 2022            Location: Python 3.10.6                                          |
# Created to fulfill requirements for CoSC 1336, Sec. 006, Fall 2022                                      |
#==========================================================================================================
# Program Summary: The program will accept ten integers to become a list and a search number. It will     |
# then create two other list of the integers greater than the search number and of the integers less than |
# the search number. Lastly it will sort the three lists in ascending and descending order.               |
#==========================================================================================================


#==========================================================================================================
# Function name: main                    Author: Jamie Cantu                                              |
# Date Written: Oct. 20, 2022            Location: Python 3.10.6                                          |
#==========================================================================================================
# Purpose of Function: The function will accept ten integers to be in a list and an int to search by.     |
# Then it will call the display_larger function.                                                          |
#==========================================================================================================
# Data Dictionary:                                                                                        |
# index         int       [0-inf)       Represents a value in the numbers list.                           |
# numbers       list                    Ten numbers inserted by the user.                                 |
# searchNum     int       [0-inf)       An integer the user wants to search the list (numbers) by.        |
#==========================================================================================================

def main() :
    print ("Enter a list of 10 integers")
    numbers = [0] * 10         # Create a list w/ ten items
    for index in range (len(numbers)):
        numbers[index] = int (input ("Enter a number: "))
        # User fills out list

    searchNum = int (input ("Enter the number you wish to test if the list elements are greater than: "))
    # User inputs a number to search the list by
    print ("Number: ", searchNum)
   
    
    print ("List of numbers: ")
    print (numbers)
    # Print list

    display_larger(numbers, searchNum)
    # Call display_larger function

        
#==========================================================================================================
# Function name: display_larger         Author: Jamie Cantu                                               |
# Date Written: Oct. 20, 2022           Location: Python 3.10.6                                           |
#==========================================================================================================
# Purpose of Function: The function will determine the integers in the numbers list that are both greater |
# than and less than the searchNum, and put them in their own lists. Then it will sort each of them.      | 
#==========================================================================================================
# Data Dictionary:                                                                                        |
# larger        list          The integers from the numbers list that are greater than the searchNum.     |
# less          list          The integers from the numbers list that are less than the searchNum.        |
# numbers       list          Represents the numbers list in main.                                        |
# searchNum     int     [0-inf)      Represents the searchNum from main.                                  |
# value         int     [0-inf)      Represents a value in the numbers list.                              |
#==========================================================================================================

def display_larger(numbers, searchNum) :
    larger = []          # Empty list for numbers larger than searchNum
    for value in range (len(numbers)):
        if (numbers[value]) > searchNum:
            larger.append(numbers[value])
            # Add numbers that are larger to larger list 
    print ("List of numbers that are larger than ", searchNum, ":", sep= "")
    print (larger)

            
    less = []          # Empty list for numbers less than searchNum
    for value in range (len(numbers)):
        if (numbers[value]) < searchNum:
            less.append(numbers[value])
            # Add numbers that are less than to less list
    print ("List of numbers that are less than ", searchNum, ":", sep= "")
    print (less)


    # Ascending sort for lists
    print ("The sorted list of numbers is:")
    numbers.sort()
    print (numbers)

    print ("The sorted list of numbers larger than 45:")
    larger.sort()
    print (larger)
    
    print ("The sorted list of numbers smaller than 45:")
    less.sort()
    print (less)


    # Descending sort for lists
    print ("The descending sorted list of numbers is:")
    numbers.reverse()
    print (numbers)

    print ("The descending sorted list of numbers larger than 45:")
    larger.reverse()
    print (larger)
    
    print ("The descending sorted list of numbers smaller than 45:")
    less.reverse()
    print (less)     

    
main()
# Call main function
