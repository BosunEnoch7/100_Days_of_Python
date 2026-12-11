# Day 7: Hangman
import random

# The word list and the ASCII art live in their own files (hangman_words.py and
# hangman_art.py). Keep all three files in the same folder.
from hangman_words import word_list
from hangman_art import logo, stages

# Player starts with 6 lives.
lives = 6

# Show the game logo.
print(logo)

# Pick a random word from the list.
chosen_word = random.choice(word_list)
# print(f"(Testing only) The word is {chosen_word}")   # un-comment to cheat while testing

# Build the starting display: one underscore for every letter in the word.
placeholder = ""
for _ in chosen_word:
    placeholder += "_"
print("Word to guess: " + placeholder)

game_over = False
correct_letters = []   # letters the player guessed correctly (used to build the display)
guessed_letters = []   # every letter the player has tried (right or wrong)

# Keep playing until the player wins or runs out of lives.
while not game_over:
    print(f"\n**************************** {lives}/6 LIVES LEFT ****************************")
    guess = input("Guess a letter: ").lower()

    # Make sure the input is exactly one letter.
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
        continue

    # Don't punish the player for repeating a guess.
    if guess in guessed_letters:
        print(f"You've already guessed '{guess}'. Try a different letter.")
        continue
    guessed_letters.append(guess)

    # Rebuild the display: show a letter if it was guessed, otherwise an underscore.
    display = ""
    for letter in chosen_word:
        if letter == guess:
            display += letter
            correct_letters.append(guess)
        elif letter in correct_letters:
            display += letter
        else:
            display += "_"
    print("Word to guess: " + display)

    # Wrong guess: lose a life.
    if guess not in chosen_word:
        lives -= 1
        print(f"You guessed '{guess}', that's not in the word. You lose a life.")
        if lives == 0:
            game_over = True
            print(f"*********************** YOU LOSE ***********************")
            print(f"The word was: {chosen_word}")

    # No underscores left means the player found every letter.
    if "_" not in display:
        game_over = True
        print("**************************** YOU WIN ****************************")

    # Draw the hangman for the current number of lives.
    print(stages[lives])