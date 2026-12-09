import random

# STEP 1: Define Secret Word and Cast to Mutable List
secret_word = "dungeon"
letter_tiles = list(secret_word)
print("Character List:", letter_tiles)

# STEP 2: Shuffle In-Place & Guard Against Unscrambled Output
scrambled_word = secret_word
while scrambled_word == secret_word and len(secret_word) > 1:
    random.shuffle(letter_tiles)
    scrambled_word = "".join(letter_tiles)

print(f"\nEncrypted Signal: {scrambled_word.upper()}")

# STEP 3: Guessing Loop with Attempts
attempts = 3
while attempts > 0:
    guess = input(f"Decrypt word ({attempts} attempts left): ").strip().lower()
    if guess == secret_word:
        print("ACCESS GRANTED! Signal successfully decrypted!")
        break
    else:
        attempts -= 1
        print("Incorrect decryption.")

if attempts == 0:
    print(f"LOCKOUT! The original word was '{secret_word}'.")