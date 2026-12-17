
import random

# Words used in the game
words = ["python", "apple", "coding", "computer", "school"]

# Hangman drawings
hangman = [
    """
      -----
      |   |
          |
          
          |
          |
    =========
    """,
    """
      -----
      |   |
      O   |
          |
          |
    =========
    """,
    """
      -----
      |   |
      O   |
      |   |
          |
    =========
    """,
    """
      -----
      |   |
      O   |
     /|   |
          |
    =========
    """,
    """
      -----
      |   |
      O   |
     /|\\  |
          |
    =========
    """,
    """
      -----
      |   |
      O   |
     /|\\  |
     /    |
    =========
    """,
    """
      -----
      |   |
      O   |
     /|\\  |
     / \\  |
    =========
    """
]

print("================================")
print("       HANGMAN GAME")
print("================================")

while True:

    # Select a random word
    secret_word = random.choice(words)

    guessed = []
    wrong = 0
    chances = 6

    print("\nGuess the hidden word!")
    print("You have 6 chances.")

    while wrong < chances:

        print(hangman[wrong])

        # Show the guessed letters
        for letter in secret_word:
            if letter in guessed:
                print(letter, end=" ")
            else:
                print("_", end=" ")

        print()

        # Check whether the player has won
        if all(letter in guessed for letter in secret_word):
            print("\nCongratulations! You won!")
            break

        guess = input("\nEnter a letter: ").lower().strip()

        # Check the input
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter one alphabet only.")
            continue

        if guess in guessed:
            print("You already guessed that letter.")
            continue

        guessed.append(guess)

        if guess in secret_word:
            print("Good guess!")
        else:
            wrong += 1
            print("Wrong guess!")
            print("Chances left:", chances - wrong)

    else:
        print(hangman[wrong])
        print("\nGame Over!")
        print("The word was:", secret_word)

    # Ask to play again
    again = input("\nDo you want to play again? (yes/no): ").lower()

    if again != "yes":
        print("\nThank you for playing!")
        print("Keep learning Python!")
        break
