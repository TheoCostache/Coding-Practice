from game_data import data
import random

game = True

highscore = 1
level = 1


def show_followers():
    print(f"{first} has {data[1]["follower_count"]} and\n{second} has {data[2]["follower_count"]}")



while game:
    print(f"Highscore {highscore}")
    print(f"Level {level}")
    random.shuffle(data)

    # I chose 1 and 2 for consistency purposes.
    first = f"{data[1]["name"]}, a {data[1]["description"]} from {data[1]["country"]}"
    second = f"{data[2]["name"]}, a {data[2]["description"]} from {data[2]["country"]}"

    user_guess = input(f"\nWho has more Instagram followers?\n\n(1) {first} or\n(2) {second}?\n")
    correct_guess = ""

    if data[1]["follower_count"] > data[2]["follower_count"]:
        correct_guess = "1"
    elif data[1]["follower_count"] < data[2]["follower_count"]:
        correct_guess = "2"
    else:
        correct_guess = "draw"

    if user_guess == correct_guess or correct_guess == "draw":
        print("CORRECT!")
        show_followers()
        level += 1
    elif user_guess != correct_guess:
        print("WRONG!")
        show_followers()
        level = 1

    if level > highscore:
        highscore = level
    print("\n")