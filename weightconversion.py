# Weight conversion

weight = float(input("Enter your Weight: "))
unit = input("Enter your Unit: Kilogram or pound? (K or L")

if unit == "K":
    weight = round(weight * 2.205,3)
    print(f"{weight} {unit}")
elif unit == "L":
    weight = round(weight/2.205,3)
    print(f"{weight} {unit}")
else:
    print(f"{unit} is not a valid unit")

