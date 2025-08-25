Operator = input("Choose an operator (+-/*): ")
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

if Operator == "+":
    result = num1 + num2
    print(result)
elif Operator == "-":
     result = num1 - num2
     print(result)
elif Operator == "/":
     result = num1 / num2
     print(result)
elif Operator == "*":
     result = num1 * num2
     print(result)
else:
     result = "Invalid {operator} try again"

     print(result)