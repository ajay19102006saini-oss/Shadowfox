import random



WORDS = [
    ("python", "Programming Language"),
    ("computer", "Electronic Device"),
    ("keyboard", "Computer Accessory"),
    ("monitor", "Display Device"),
    ("algorithm", "Programming Concept"),
    ("variable", "Programming Concept"),
    ("function", "Programming Concept"),
    ("compiler", "Software Tool"),
    ("database", "Stores Data"),
    ("internet", "Global Network"),
    ("apple", "Fruit"),
    ("banana", "Fruit"),
    ("orange", "Fruit"),
    ("elephant", "Animal"),
    ("tiger", "Animal"),
    ("guitar", "Musical Instrument"),
    ("cricket", "Sport"),
    ("football", "Sport"),
    ("mountain", "Nature"),
    ("ocean", "Water Body")
]



HANGMAN = [
"""
  +---+
  |   |
      |
      |
      |
      |
=========
""",
"""
  +---+
  |   |
  O   |
      |
      |
      |
=========
""",
"""
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
""",
"""
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
""",
"""
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========
""",
"""
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========
""",
"""
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========
"""
]


def play_game():
    word, hint = random.choice(WORDS)
    guessed_letters = set()
    wrong_guesses = 0
    max_wrong = len(HANGMAN) - 1

    print("\n===================================")
    print("         HANGMAN GAME")
    print("===================================")
    print(f"\nHint: {hint}")

    while wrong_guesses < max_wrong:

        print(HANGMAN[wrong_guesses])

        display = ""

        for letter in word:
            if letter in guessed_letters:
                display += letter + " "
            else:
                display += "_ "

        print("Word:", display)

        if "_" not in display:
            print("\nCongratulations! You guessed the word correctly.")
            return

        guess = input("\nEnter a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single alphabet letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.add(guess)

        if guess in word:
            print("Correct!")
        else:
            wrong_guesses += 1
            print("Wrong!")
            print(f"Lives Remaining: {max_wrong - wrong_guesses}")

    print(HANGMAN[max_wrong])
    print("\nGame Over!")
    print(f"The correct word was: {word.upper()}")


def main():
    while True:
        play_game()

        choice = input("\nDo you want to play again? (y/n): ").lower().strip()

        if choice != "y":
            print("\nThank you for playing!")
            break


if __name__ == "__main__":
    main()