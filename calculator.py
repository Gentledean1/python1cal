num1 = float(input("Enter first number here: "))
operator = input("Enter the operator you choose to use here: ")
num2 = float(input("Enter second number here: "))
if operator == "+":
    result = num1 + num2
elif operator == "-":
    result = num1 - num2
elif operator == "/":
    result = num1 / num2
    if num2 != 0:
        result = num1 / num2
    else:
        print("Error! Invalid input as it cannot be divisible by zero.")
    if num1 != 0:
        result = num1 / num2
    else:
        print("Error! Invalid input as it cannot be divisible by zero.")
elif operator == "*":
    result = num1 * num2
else:
    result = "Invalid input/operation!"

print("Result:", result)
