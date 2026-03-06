# ============================================
# Program: Multi-Operation Calculator (Basic Version)
# Student Name: Divyansh Shinde
# Class: 11th
# Description: A calculator that performs various mathematical operations
# Operations: Add, Subtract, Multiply, Divide, Square, Cube, Square Root
# ============================================

import math

# Function to perform addition
def add(a, b):
    """Add two numbers and print result"""
    print(f"{a} + {b} = {a + b}")

# Function to perform subtraction
def subtract(a, b):
    """Subtract b from a and print result"""
    print(f"{a} - {b} = {a - b}")

# Function to perform multiplication
def multiply(a, b):
    """Multiply two numbers and print result"""
    print(f"{a} * {b} = {a * b}")

# Function to perform division
def divide(a, b):
    """Divide a by b with zero-check and print result"""
    if b != 0:
        print(f"{a} / {b} = {a / b}")
    else:
        print("Cannot divide by zero")

# Function to calculate square of a number
def square(a):
    """Calculate square of a number and print result"""
    print(f"{a}² = {a ** 2}")

# Function to calculate cube of a number
def cube(a):
    """Calculate cube of a number and print result"""
    print(f"{a}³ = {a ** 3}")

# Function to calculate square root of a number
def square_root(a):
    """Calculate square root with non-negative check and print result"""
    if a >= 0:
        print(f"√{a} = {math.sqrt(a)}")
    else:
        print("Invalid input")

# Main program loop
while True:
    # Display menu options
    print("""
===== CALCULATOR =====
1. Add
2. Subtract
3. Multiply
4. Divide
5. Square
6. Cube
7. Square Root
8. Exit
""")

    # Get user's choice
    choice = int(input("Enter choice: "))

    # Check if user wants binary operations (require two numbers)
    if choice in [1,2,3,4]:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

    # Check if user wants unary operations (require one number)
    elif choice in [5,6,7]:
        a = float(input("Enter number: "))

    # Perform operation based on choice
    if choice == 1:
        add(a,b)

    elif choice == 2:
        subtract(a,b)

    elif choice == 3:
        multiply(a,b)

    elif choice == 4:
        divide(a,b)

    elif choice == 5:
        square(a)

    elif choice == 6:
        cube(a)

    elif choice == 7:
        square_root(a)

    elif choice == 8:
        print("Thank you for using calculator")
        break  # Exit the loop and end the program

    else:
        print("Invalid choice")

