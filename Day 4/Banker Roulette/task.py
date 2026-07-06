friends = ["Alice", "Bob", "Charlie", "David", "Emanuel"]

import random
payment = random.randint(0, 4)
if payment == 0:
    print("alice")
elif payment == 1:
    print("bob")
elif payment == 2:
    print("charlie")
elif payment == 3:
    print("david")
else:
    print("emanuel")
