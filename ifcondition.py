#if do something ,if true else do something in else

age = int(input("What is your age?"))

if age>=18:
    print("You are now signed up")
elif age<0:
    print("not born")
else:
    print("You are not signed up")

response = input("Would you like to go back to? Y/N")

if response == "Y":
    print("Yes")
else:
    print("No")