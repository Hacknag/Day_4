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

options_image = [rock, paper, scissors]
options = ["Rock", "Paper", "Scissors"]

import  random

user_Selection = int(input("What do you choose? Type 0 for Rock, 1 for Paper, 2 for Scissors. \n"))
pc_Selection = random.randint(0, 2)


if user_Selection == 0:
    #ROCK
    print(f"You chose {options[user_Selection]}\n{options_image[user_Selection]}")
    if pc_Selection == 0:
        # ROCK
        print(f"The computer chose {options[pc_Selection]}\n{options_image[pc_Selection]}")
        print("\n It is a draw!")
    elif pc_Selection == 1:
        #PAPER
        print(f"The computer chose {options[pc_Selection]}\n{options_image[pc_Selection]}")
        print("\n You lose!")
    else:
        #SCISSORS
        print(f"The computer chose {options[pc_Selection]}\n{options_image[pc_Selection]}")
        print("\n You won!")

elif user_Selection == 1:
    #PAPER
    print(f"You chose {options[user_Selection]}\n{options_image[user_Selection]}")
    if pc_Selection == 0:
        #ROCK
        print(f"The computer chose {options[pc_Selection]}\n{options_image[pc_Selection]}")
        print("\n You won!")
    elif pc_Selection == 1:
        #PAPER
        print(f"The computer chose {options[pc_Selection]}\n{options_image[pc_Selection]}")
        print("\n It is a draw!")
    else:
        #SCISSORS
        print(f"The computer chose {options[pc_Selection]}\n{options_image[pc_Selection]}")
        print("\n You lose!")

elif user_Selection == 2:
    # SCISSORS
    print(f"You chose {options[user_Selection]}\n{options_image[user_Selection]}")
    if pc_Selection == 0:
        #ROCK
        print(f"The computer chose {options[pc_Selection]}\n{options_image[pc_Selection]}")
        print("\n You lose!")
    elif pc_Selection == 1:
        #PAPER
        print(f"The computer chose {options[pc_Selection]}\n{options_image[pc_Selection]}")
        print("\n You won!")
    else:
        #SCISSORS
        print(f"The computer chose {options[pc_Selection]}\n{options_image[pc_Selection]}")
        print("\n It is a draw!")

else:
    print("You entered an invalid option, please try again.")