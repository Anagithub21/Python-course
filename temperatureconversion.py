
unit = input("Please enter your unit: (C or F")
temp = float(input("Please enter your temperature: (C or F)"))

if unit == "C":
    temp = round(temp * 9 / 5 + 32,1)
    print(f"{temp} F")
elif unit == "F":
    temp = round((temp -32)* 5 / 9 ,1)
    print(f"{temp} C")
else:
    print(f"{unit} is not a valid unit")