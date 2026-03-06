# ============================================
# Program: Greatest of Three Numbers
# Student Name: Divyansh Shinde
# Class: 11th
# Method: If-Elif-Else
# Description: Find the greatest among three numbers using conditional statements
# ============================================

# Input: Take three numbers from the user
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))

# Logic: Compare all three numbers using if-elif-else statements
if a >= b and a >= c:
    print("Greatest number is:", a)
elif b >= a and b >= c:
    print("Greatest number is:", b)
else:
    # If neither a nor b is greatest, then c must be the greatest
    print("Greatest number is:", c)