import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

# Store the artwork in a list for easy access via index
game_images = [rock, paper, scissors]

# 1. Get the user's choice
user_choice = int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors.\n"))

# Check for invalid inputs first to prevent errors
if user_choice >= 3 or user_choice < 0:
    print("You typed an invalid number. You lose!")
else:
    # Print user's choice artwork
    print(game_images[user_choice])

    # 2. Generate and print the computer's choice
    computer_choice = random.randint(0,2)
    print("Computer chose:")
    print(game_images[computer_choice])

    # 3. Determine the winner using game logic
    if user_choice == 0 and computer_choice == 2:
        print("You win!")
    elif computer_choice == 0 and user_choice == 2:
        print("You lose")
    elif computer_choice > user_choice:
        print("You lose")
    elif user_choice > computer_choice:
        print("You win!")
    elif computer_choice == user_choice:
        print("It's a draw")