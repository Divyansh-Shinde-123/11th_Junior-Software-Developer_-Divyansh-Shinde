# ============================================
# Program: Multi-Operation Calculator (Advanced Version)
# Student Name: Divyansh Shinde
# Class: 11th
# Description: Advanced calculator with improved code structure and error handling
# Uses functions that return values instead of printing directly
# Features: Better organization, error handling, and cleaner code
# ============================================

import math

# ===== OPERATION FUNCTIONS =====

def add(a, b):
    """Addition: Returns the sum of two numbers"""
    return f"{a} + {b} = {a + b}"

def subtract(a, b):
    """Subtraction: Returns the difference"""
    return f"{a} - {b} = {a - b}"

def multiply(a, b):
    """Multiplication: Returns the product"""
    return f"{a} * {b} = {a * b}"

def divide(a, b):
    """Division: Returns the quotient with zero-check"""
    if b == 0:
        return "Cannot divide by zero"
    return f"{a} / {b} = {a / b}"

def square(a):
    """Square: Returns the square of a number"""
    return f"{a}² = {a ** 2}"

def cube(a):
    """Cube: Returns the cube of a number"""
    return f"{a}³ = {a ** 3}"

def square_root(a):
    """Square Root: Returns the square root with non-negative check"""
    if a < 0:
        return "Invalid input"
    return f"√{a} = {math.sqrt(a)}"


# ===== OPERATIONS DICTIONARY =====
# Maps choice numbers to operation names and their corresponding functions
operations = {
    1: ("Addition", add),
    2: ("Subtraction", subtract),
    3: ("Multiplication", multiply),
    4: ("Division", divide),
    5: ("Square", square),
    6: ("Cube", cube),
    7: ("Square Root", square_root)
}


# ===== MENU FUNCTION =====

def show_menu():
    """Display the calculator menu options"""
    print("""
===== ADVANCED CALCULATOR =====
1. Add
2. Subtract
3. Multiply
4. Divide
5. Square
6. Cube
7. Square Root
8. Exit
""")


# ===== MAIN FUNCTION =====

def main():
    """Main calculator loop with user interaction"""

    while True:
        # Show menu
        show_menu()

        # Get user choice with error handling
        try:
            choice = int(input("Enter choice: "))
        except ValueError:
            print("Invalid input")
            continue

        # Check for exit option
        if choice == 8:
            print("Thank you for using calculator 😊")
            break

        # Get the operation from dictionary
        operation = operations.get(choice)

        # Check if valid choice
        if not operation:
            print("Invalid choice")
            continue

        # Unpack operation name and function
        name, func = operation

        # Get inputs based on operation type
        if choice in [1,2,3,4]:  # Binary operations
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            result = func(a,b)

        else:  # Unary operations
            a = float(input("Enter number: "))
            result = func(a)

        # Display formatted result
        print(f"""
Operation : {name}
Result    : {result}
""")


# ===== PROGRAM ENTRY POINT =====

if __name__ == "__main__":
    main()