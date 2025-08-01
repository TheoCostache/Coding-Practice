import random
from word_list import word_list
from stages import stages

chosen_word = random.choice(word_list)

display = "_" * len(chosen_word)

print(display)

correct_letters = []

lives = 6

while "_" in display:

    if lives > 0:
        display = ""
        guess = input("What letter do you choose? ")

        for x in chosen_word:
            if x == guess:
                display += x
                correct_letters.append(x)
            elif x in correct_letters:
                display += x
            else:
                display += "_"

        if guess not in chosen_word:
            lives -= 1
        else:
            lives += 0

        print(display)
        print(f"You have {lives} lives!")
        print(stages[int(lives)])

    else:
        display = ""
        print("YOU LOST!")
        print(f"It was {chosen_word}, dummy...")

if lives != 0:
    print("YOU WON!")