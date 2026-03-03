import random

while True:   # Main game loop

    secret_number = random.randint(1, 10)
    attempts = 0
    max_attempts = 3

    print("\nWelcome to the number guessing game!")
    print("You only have 3 attempts to guess the number!")
    print("I am thinking a number between 1 to 10")

    while attempts < max_attempts:
        try:
            guess = int(input("Enter your guess: "))
        except ValueError:
            print("Please enter a valid number")
            continue

        attempts += 1

        if guess < secret_number:
            print("Too low! Try again.")
        elif guess > secret_number:
            print("Too high! Try again.")
        else:
            print("Congratulations! You guessed it!")
            print(f"It took you {attempts} attempts")
            break

        remaining = max_attempts - attempts
        print(f"You only have {remaining} attempts left")

    if attempts == max_attempts and guess != secret_number:
        print("GAME OVER")
        print(f"The correct number was: {secret_number}")

    play_again = input("Do you want to play again? (yes/no): ").lower()

    if play_again != "yes":
        print("Thanks for playing! Goodbye.")
        break   