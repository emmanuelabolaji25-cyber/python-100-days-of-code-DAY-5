print("Welcome to Python Pizza Deliveries!")
size = input("What size pizza do you want? S, M or L: ")
add_pepperoni = input("Do you want pepperoni on your pizza? Y or N: ")
extra_cheese = input("Do you want extra cheese? Y or N: ")

# 1. Set the base price based on pizza size
bill = 0
if size == "S":
    bill = 15
elif size == "M":
    bill = 20
else:
    bill = 25

# 2. Add the cost for pepperoni based on pizza size
if add_pepperoni == "Y":
    if size == "S":
        bill += 2
    else:
        bill += 3

# 3. Add the cost for extra cheese
if extra_cheese == "Y":
    bill += 1

print(f"Your final bill is: ${bill}.")
