
# ==========================================
# PROJECT 01: SIMPLE CALCULATOR
# Author: Shreja Verma
# Description: Performs basic arithmetic operations
# ==========================================

# Display the calculator welcome message
print("================================")
print("       PYTHON CALCULATOR")
print("================================")

# Take the first number from the user
num1 = float(input("Enter the first number: "))

# Take the second number from the user
num2 = float(input("Enter the second number: "))

# Display available operations
print("\nSelect an operation:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")

# Ask the user to select an operation
choice = input("\nEnter your choice (1-4): ")

# Perform the selected operation
if choice == "1":
    result = num1 + num2
    print("\nResult:", result)

elif choice == "2":
    result = num1 - num2
    print("\nResult:", result)

elif choice == "3":
    result = num1 * num2
    print("\nResult:", result)

elif choice == "4":
    # Check whether the second number is zero
    if num2 == 0:
        print("\nError: Division by zero is not allowed.")
    else:
        result = num1 / num2
        print("\nResult:", result)

else:
    # Display an error for an invalid choice
    print("\nInvalid choice! Please select between 1 and 4.")

print("\nThank you for using Python Calculator!")
