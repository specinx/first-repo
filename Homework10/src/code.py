import random

def get_guess():

    while True:
        try:
            return int(input("Enter your indulgence (1-100): "))
        except ValueError:
            print("Be kind, enter the whole number.")

def play_game():
    secret_number = random.randint(1, 100) 
    max_attempts = 5

    print("I guessed a number from 1 to 100. You have 5 trials to guess it.")

    for attempt in range(1, max_attempts + 1):
        print(f"Attempt {attempt} with {max_attempts}")
        guess = get_guess()

        if guess == secret_number:
            print("Let's go! You guessed the number correctly.")
            return
        elif guess > secret_number:
            print("Too high")
        else:
            print("Too low")

    print(f" You have run out of samples. Correct number {secret_number}")

play_game()

input("\nPress Enter to exit...")  # pause to keep the window from closing