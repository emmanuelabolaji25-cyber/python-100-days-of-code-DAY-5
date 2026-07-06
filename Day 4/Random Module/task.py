import random

igr = random.randint(1, 10)
print(igr)

flt = random.random()
print(flt)

fltt = random.uniform(1.7, 20.3)
print(fltt)


choice = random.randint(0, 1)
if choice == 0:
    print("heads")
else:
    print("tails")
