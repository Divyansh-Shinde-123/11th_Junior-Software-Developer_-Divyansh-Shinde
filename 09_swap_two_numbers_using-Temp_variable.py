# ============================================
# Program: Swap Two Numbers Using Temporary Variable
# Student Name: Divyansh Shinde
# Class: 11th
# Method: Using Temporary Variable
# Description: Exchange the values of two variables using a third temporary variable
# ============================================

# Input: Take two numbers from the user
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

# Display original values
print("Before swapping:")
print("A =", a)
print("B =", b)

# Swap logic using temporary variable
temp = a  # Store the value of a in a temporary variable
a = b     # Assign the value of b to a
b = temp  # Assign the value stored in temp (original a) to b

# Display values after swapping
print("After swapping:")
print("A =", a)
print("B =", b)
