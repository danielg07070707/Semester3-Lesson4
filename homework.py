# homework: in class, we drew one carrot inside our canvas
# TODO: by calling the draw_carrot() function, draw 10 carrots with random spawn positions inside the canvas.
# A hint has been given to you.
# website to run turtle is https://play.pyroom.app/playground

import random

word_list = ["lion","tiger","elephant","giraffe","zebra","kangaroo","koala","panda",
             "penguin","dolphin","whale","shark","eagle","owl","wolf","fox","bear","cheetah","crocodile","gorilla"]
word = random.choice(word_list)
display = ["_"] * len(word)

strike_count = 8  # total strike count
current_strike = 0  # how many strikes the player currently has

while "_" in display and current_strike < strike_count:
    print("Word is: ", end="")
    for letter in display:
        print(letter, end=" ")
    print()  # begins next message on a new line
    
    letter = input("Enter the next letter: ")
    letter_found = False

    for i in range(len(word)):
        if word[i] == letter:
            display[i] = letter
            letter_found = True  # mark that a matching letter was found

    # Increase strike count if the guessed letter wasn't in the word
    if not letter_found:
        current_strike += 1
        print(f"Wrong! Strikes: {current_strike}/{strike_count}")

# Check if the player won or ran out of strikes
if "_" not in display:
    print("You got it!")
    print("The word is " + word)
else:
    print("Out of strikes! Game over.")




















