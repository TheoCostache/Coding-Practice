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

options = [rock, paper, scissors]



computer_score = 0
user_score = 0

print("First to 10 wins!")

while computer_score != 10 and user_score != 10:
    x = random.randint(0, 2)

    print(f"You have {user_score} points!\nComputer has {computer_score} points!")
    user_choice = input("Rock, Paper, Scissors? r, p, or s\n")

    if user_choice == "r" and x == 0:
        print(f"{rock}\nDRAW")
    elif user_choice == "r" and x == 1:
        print(f"{paper}\nYOU LOSE")
        computer_score += 1
    elif user_choice == "r" and x == 2:
        print(f"{scissors}\nYOU WIN")
        user_score += 1

    elif user_choice == "p" and x == 0:
        print(f"{rock}\nYOU WIN")
        user_score += 1
    elif user_choice == "p" and x == 1:
        print(f"{paper}\nDRAW")
    elif user_choice == "p" and x == 2:
        print(f"{scissors}\nYOU LOSE")
        computer_score += 1

    elif user_choice == "s" and x == 0:
        print(f"{rock}\nYOU LOSE")
        computer_score += 1
    elif user_choice == "s" and x == 1:
        print(f"{paper}\nYOU WIN")
        user_score += 1
    elif user_choice == "s" and x == 2:
        print(f"{scissors}\nDRAW")

    else:
        print("Choose a valid answer!")

winner = ""

if user_score > computer_score:
    winner = "YOU"
else:
    winner = "Computer"


print(f"Game Over! {winner} WON!")