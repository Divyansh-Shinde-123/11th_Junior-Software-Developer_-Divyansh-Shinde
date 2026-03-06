# ============================================
# Program: Greatest of Three Numbers
# Student Name: Divyansh Shinde
# Class: 11th
# Method: Nested If Statements
# Description: Find the greatest among three numbers using nested if-else
# ============================================

# Input: Take three numbers from the user
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))

# Logic: Use nested if-else to compare numbers hierarchically
if a > b:
    # If a is greater than b, check if a is greater than c
    if a > c:
        print(f"Greatest number is {a}")
    else:
        print(f"Greatest number is {c}")
else:
    # If a is not greater than b, then check between b and c
    if b > c:
        print(f"Greatest number is {b}")
    else:
        print(f"Greatest number is {c}")