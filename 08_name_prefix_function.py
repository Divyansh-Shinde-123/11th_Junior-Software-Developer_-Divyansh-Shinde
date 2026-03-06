# ============================================
# Program: Add Name Prefix Based on Gender
# Student Name: Divyansh Shinde
# Class: 11th
# Description: Add appropriate title (Mr./Ms.) to a name based on gender
# ============================================

# Define a function to add prefix based on gender
def add_prefix (name, gender):
    """Function to add appropriate prefix (Mr./Ms.) to the name"""
    if gender.upper() == 'M' :
        print(f"Mr. {name}")
    elif gender.upper() == 'F' :
        print(f"Ms. {name}")
    else:
        print("Invalid gender")


# Input: Take name and gender from the user
name = str(input("Enter name: "))
gender = str(input("Enter gender (M/F): "))

# Call the function to display the name with appropriate prefix
add_prefix (name, gender)
