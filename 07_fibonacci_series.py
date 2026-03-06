# ============================================
# Program: Fibonacci Series Generator
# Student Name: Divyansh Shinde
# Class: 11th
# Description: Generate Fibonacci series up to n terms
# Note: Fibonacci series starts with 0, 1 and each term is sum of previous two terms
# ============================================

# Input: Take number of terms from the user
n = int(input("Enter number of terms: "))

# Initialize first two terms of Fibonacci series
first = 0
second = 1

print("Fibonacci Series:")

# Use for loop to generate n terms of the series
for i in range(n):
    print(first, end=" ")  # Print current first term
    # Calculate next term by adding first and second
    temp = first + second
    # Shift the terms for next iteration
    first = second
    second = temp