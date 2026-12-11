
import random

print("🎮 WELCOME TO THE NUMBER GUESSING GAME!")
print("---------------------------------------")

secret_number = random.randint(1, 100)
attempts = 0

while True:
    guess = int(input("Guess a number (1-100): "))
    attempts += 1

    if guess < secret_number:
        print("📉 Too low! Try again.")

    elif guess > secret_number:
        print("📈 Too high! Try again.")

    else:
        print("🎉 CONGRATULATIONS! YOU WON!")
        print("The secret number was:", secret_number)
        print("Total attempts:", attempts)
        break

print("Thanks for playing! 😊")
