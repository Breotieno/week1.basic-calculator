#Ask user for two numbers
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
#Ask user for the operation
operation = input("Enter operation (+, -, *, /): ") 
#perform the operation
if operation == "+":
    result = num1 + num2
elif operation == "-":
    result = num1 - num2
elif operation == "*":
    result = num1 * num2
elif operation == "/":
    if num2 != 0:
        result = num1 / num2
    else:
        result = "Error! Division by zero."
else:
    result = "invalid operation"
print("The result is:", result)