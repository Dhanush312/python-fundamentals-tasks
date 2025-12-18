# Simple Calculator
# This program performs basic arithmetic operations: addition, subtraction, multiplication, and division.

# Input two numbers and the operation to be performed
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

# Input the operation to be performed
operation = input("Enter the operation (+, -, *, /, //, %, **): ")

# Perform the operation and display the result
if operation == "+":
    result = num1 + num2
elif operation == "-":
    result = num1 - num2
elif operation == "*":
    result = num1 * num2
elif operation == "/":
    if num2  != 0:
        result = num1 / num2
    else:
        result = "Error: Division by zero is not allowed."
else:
    result = "Error: Invalid operation."


print(f"The result is: {result}")