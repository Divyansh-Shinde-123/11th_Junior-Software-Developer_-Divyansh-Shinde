# ============================================
# Program: Dollar to INR Currency Converter
# Student Name: Divyansh Shinde
# Class: 11th
# Description: Convert currency from US Dollar (USD) to Indian Rupees (INR)
# ============================================

# Input: Take dollar amount from the user
dollar = float(input("Enter amount in Dollar: "))

# Input: Take the current exchange rate from the user
rate = float(input("Enter conversion or exchange rate: "))   

# Conversion: Multiply dollar amount by the exchange rate
inr = dollar * rate

# Output: Display the conversion result
print(f"{dollar} USD = {inr} INR")