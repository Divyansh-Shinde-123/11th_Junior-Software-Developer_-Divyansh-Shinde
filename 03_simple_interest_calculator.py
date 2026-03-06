
# ============================================
# Program: Simple Interest Calculator
# Student Name: Divyansh Shinde
# Class: 11th
# Description: Calculate simple interest and total amount using formula SI = (P*R*T)/100
# ============================================

# Input: Take principal, rate, and time from the user
principal = float(input("Enter Principal amount: "))
rate = float(input("Enter Rate of interest: "))
time = float(input("Enter Time: "))

# Calculate Simple Interest using the formula: SI = (P × R × T) / 100
Simple_intrest = (principal * rate * time) / 100
# Calculate Total Amount: A = Principal + Simple Interest
amount = principal + Simple_intrest

# Output the results
print(f"Simple Interest = {Simple_intrest}")
print(f"Total Amount = {amount}")