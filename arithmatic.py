
#Arithmatic
#math module for all maths operations
import math
friends = 0

#Augemented assignmnets
friends+=15
friends-=2
friends*=2
friends/=2
friends**=2
friends%=2

x=3.14
y =-4

print(round(x))
print(abs(y))
print(pow(x,2))
print(max(x,y))
print(min(x,y))
print(f"You have {friends}")
print(math.ceil(x))
print(math.floor(x))

#Excercise 1 Circumference of circle 2 pi r

radius = float(input("Enter radius: "))

circumference = 2*math.pi*radius

print(round(circumference))

#Excercise Area pi r * r

area = math.pi * pow(radius, 2)

print("area is", round(area))

#Excercise H of triangle

a = int(input("Enter a number: "))
b = int(input("Enter another number: "))

c = math.sqrt(pow(a,2)+pow(b,2))

print(c)