# ============================================
# Program: Swap Two Numbers (Addition/Subtraction Method)
# Student Name: Divyansh Shinde
# Class: 11th
# Method: Using Mathematical Operations (a+b and a-b)
# Description: Exchange two numbers using arithmetic operations without temporary variable
# ============================================

# Input: Take two numbers from the user
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

# Display original values
print("Before swapping:")
print("A =", a)
print("B =", b)

# Swap logic using arithmetic operations
a = a + b      # a now holds sum of both numbers
b = a - b      # b gets the original value of a
a = a - b      # a gets the original value of b

# Display values after swapping
print("After swapping:")
print("A =", a)
print("B =", b)