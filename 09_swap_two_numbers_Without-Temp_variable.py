# ============================================
# Program: Swap Two Numbers (Python Tuple Method)
# Student Name: Divyansh Shinde
# Class: 11th
# Method: Python's Direct Assignment / Tuple Unpacking
# Description: Exchange two numbers using Python's elegant tuple assignment
# ============================================

# Input: Take two numbers from the user
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

# Display original values
print("Before swapping:")
print("A =", a)
print("B =", b)

# Swap logic: Python tuple unpacking allows simultaneous assignment
a, b = b, a   # Swapped directly without using a temporary variable

# Display values after swapping
print("After swapping:")
print("A =", a)
print("B =", b)
