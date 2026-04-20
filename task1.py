import random

# Predefined words
words = ["python", "computer", "coding", "project", "hangman"]

word = random.choice(words)
guessed = []
tries = 6

print("Welcome to Hangman Game")

while tries > 0:
    display = ""

    for letter in word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)

    if "_" not in display:
        print("🎉 You Won!")
        break

    guess = input("Enter a letter: ").lower()

    if guess in guessed:
        print("Already guessed!")
        continue

    guessed.append(guess)

    if guess not in word:
        tries -= 1
        print("Wrong guess! Remaining tries:", tries)

if tries == 0:
    print("❌ Game Over! Word was:", word)