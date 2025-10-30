# number_guess.py
import random

number = random.randint(1, 10)

print("🎲 Welcome to the Number Guessing Game!")
guess = int(input("Guess a number between 1 and 10: "))

if guess == number:
    print("🎉 Correct! You guessed it!")
else:
    print(f"❌ Wrong! The number was {number}.")
