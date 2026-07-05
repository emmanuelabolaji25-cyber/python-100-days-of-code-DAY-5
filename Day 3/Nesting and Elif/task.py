print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))
age = int(input("What is your age? "))

if height >= 120:
    print("You can ride the rollercoaster")
    if age >= 18:
        print("you have to pay 10$")
    elif age >= 12:
        print("you have to pay 7$")
    else:
        print("You have to pay 5$")
else:
    print("Sorry you have to grow taller before you can ride.")
