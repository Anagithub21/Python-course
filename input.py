
#input()

name = input("What is your name? ")
age = int(input("How old are you? "))
print(f"name {name}")
print("Happy Birthday")
age = age+1
print(f"age {age}")

#Excercise 1 Reactangle Area Calc

width = float(input("What is your width? "))
length = float(input("What is your length? "))

print(f"width {width}cm")
print(f"length {length}cm")
print(f"Area {width * length} cm²")

#Excercise 2 Shopping Cart Programe

item = input("What item would you like to buy")
price = float(input("What is this price? "))
quantity = int(input("How many would you like? "))

total = price * quantity

print(f"You have bought {quantity} {item}s")
print(f"total ${total}")



