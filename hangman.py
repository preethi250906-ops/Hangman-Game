
import random

words = ["python", "computer", "apple", "school", "mobile"]

stages = [
    """
     -----
     |   |
     |
     |
     |
    _|_
    """,
    """
     -----
     |   |
     |   O
     |
     |
    _|_
    """,
    """
     -----
     |   |
     |   O
     |   |
     |
    _|_
    """,
    """
     -----
     |   |
     |   O
     |  /|
     |
    _|_
    """,
    """
     -----
     |   |
     |   O
     |  /|\\
     |
    _|_
    """,
    """
     -----
     |   |
     |   O
     |  /|\\
     |  /
    _|_
    """,
    """
     -----
     |   |
     |   O
     |  /|\\
     |  / \\
    _|_
    """
]

def play_game():
    word = random.choice(words)
    guessed = set()
    wrong = set()
    attempts = 6

    print("WELCOME TO HANGMAN GAME!")

    while attempts > 0:
        display = " ".join(
            letter if letter in guessed else "_"
            for letter in word
        )

        print("\nWord:", display)
        print("Wrong guesses:", sorted(wrong))
        print("Attempts left:", attempts)

        if all(letter in guessed for letter in word):
            print("Congratulations! You won!")
            return

        guess = input("Guess a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Enter only one letter!")
            continue

        if guess in guessed or guess in wrong:
            print("Already guessed! Try another letter.")
            continue

        if guess in word:
            guessed.add(guess)
            print("Correct guess!")
        else:
            wrong.add(guess)
            attempts -= 1
            print("Wrong guess!")
            print(stages[6 - attempts])

    print("Game Over!")
    print("The word was:", word)


play_game()
