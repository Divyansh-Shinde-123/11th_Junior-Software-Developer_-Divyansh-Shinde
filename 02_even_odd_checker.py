
# ============================================
# Program: Even/Odd Number Checker
# Student Name: Divyansh Shinde
# Class: 11th
# Description: Check whether a given number is even or odd
# ============================================

# Input: Take a number from the user
num = int(input("Enter a number: "))

# Logic: If number is divisible by 2 (remainder is 0), it's even; otherwise odd
if num % 2 == 0:
    print(f"Entered number {num} is an Even number")
else:
    print(f"Entered number {num} is an Odd number")