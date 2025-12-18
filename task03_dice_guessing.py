# dice guessing game
import random # import random module to generate random numbers
num_to_guess = random.randint(1, 6) # generate a random number between 1 and 6
attempts = 0 


while True:
    user_guess = int(input("Guess a number between 1 to 6:"))
    attempts += 1
    if user_guess < num_to_guess:
        print("Too low! Try again.")
    elif user_guess > num_to_guess:
        print("Too high! Try again.")
    else:
        print(f"Congratulations! You've guessed the correct number {num_to_guess} in {attempts} attempts.")
        break # increment attempts and check if the guess is correct

