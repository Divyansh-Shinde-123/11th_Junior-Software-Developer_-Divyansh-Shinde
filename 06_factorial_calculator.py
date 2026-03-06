# ============================================
# Program: Factorial Calculator
# Student Name: Divyansh Shinde
# Class: 11th
# Description: Calculate factorial of a number using loop
# Note: Factorial of n = n! = n × (n-1) × (n-2) × ... × 1
# ============================================

# Input: Take a number from the user
n = int(input("Enter a number: "))

# Check if the number is negative (factorial not defined for negative numbers)
if n < 0:
    print ("Factorial is not defined for negative numbers.")
else:
    # Initialize factorial to 1
    factorial = 1
    # Use for loop to multiply all numbers from 1 to n
    for i in range(1, n + 1):
        factorial = factorial * i
    # Display the result
    print(f"Factorial of {n} = {factorial}")
