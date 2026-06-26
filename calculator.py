#Calculator

operator = input("Enter operator + - * / %")
number1 = float(input("Enter first number: "))
number2 = float(input("Enter second number: "))

if operator == "+":
    print(round(number1 + number2),3)
elif operator == "-":
    print(round(number1 - number2),3)
elif operator == "*":
    print(round(number1 * number2),3)
elif operator == "/":
    print(round(number1 / number2),3)
elif operator == "%":
    print(round(number1 % number2),3)
else:
    print(f"{operator} Invalid operator")