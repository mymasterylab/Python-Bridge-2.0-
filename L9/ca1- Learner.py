# STEP 1: Initialize Game State Variables

import random


secret_word = "python"

#word_list = ["algorithm", "variable", "function", "database", "compiler", "terminal"]
#secret = random.choice(word_list)

guessed_letters = []
attempts_left = 6

print("=== WELCOME TO WORD BREAKER ===")

# STEP 2: Main State-Driven Game Loop
while attempts_left > 0:
    # Build masked word dynamically each turn
    masked_tiles = []
    for char in secret_word:
        if char in guessed_letters:
            masked_tiles.append(char)
        else:
            masked_tiles.append("_")

    print("\nWord :", " ".join(masked_tiles))
    print("Used :", ", ".join(guessed_letters) if guessed_letters else "None")
    print(f"Lives: {attempts_left}")

    # Win Condition Check
    if "_" not in masked_tiles:
        print(f"\nVICTORY! You uncovered '{secret_word.upper()}'!")
        break

    # Input & Validation
    guess = input("Guess a single letter: ").strip().lower()
    if len(guess) != 1 or not guess.isalpha():
        print("Invalid input! Please enter exactly one letter (A-Z).")
        continue

    if guess in guessed_letters:
        print(f"You already guessed '{guess}'! Try a different letter.")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print(f"HIT! '{guess.upper()}' is in the word!")
    else:
        attempts_left -= 1
        print(f"MISS! '{guess.upper()}' is not in the word.")

if attempts_left == 0:
    print(f"\nGAME OVER! The secret word was '{secret_word.upper()}'.")