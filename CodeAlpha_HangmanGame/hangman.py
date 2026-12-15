
import random

# Predefined words
words = ["apple", "tiger", "python", "school", "flower"]

# Select a random word
secret_word = random.choice(words)

# Game introduction
print("================================")
print("       WELCOME TO HANGMAN")
print("================================")
print("Guess the hidden word!")

guessed_letters = []
incorrect_guesses = 0
max_attempts = 6

# Game loop
while incorrect_guesses < max_attempts:

    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    # Check whether the player won
    if all(letter in guessed_letters for letter in secret_word):
        print("\nCongratulations! You won!")
        break

    print("Incorrect guesses:", incorrect_guesses)
    print("Attempts remaining:", max_attempts - incorrect_guesses)

    guess = input("\nGuess a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet.")
        continue

    # Check repeated guesses
    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    # Check the guessed letter
    if guess in secret_word:
        print("Correct guess!")
    else:
        incorrect_guesses += 1
        print("Wrong guess!")

else:
    print("\n================================")
    print("GAME OVER! YOU LOST.")
    print("The correct word was:", secret_word)
    print("================================")
