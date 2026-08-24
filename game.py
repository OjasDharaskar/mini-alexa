import random

def play_guessing_game() -> None:
    """Runs the interactive number guessing game.
    Picks a random number between 1 and 20.
    Gives the user 5 attempts to guess the number.
    Provides higher/lower feedback and validates inputs.
    """
    secret_number = random.randint(1, 20)
    max_attempts = 5
    
    print("Assistant: I'm thinking of a number between 1 and 20.")
    print(f"Assistant: You have {max_attempts} tries to guess it!")
    
    for attempt in range(1, max_attempts + 1):
        while True:
            user_input = input(f"You (Try {attempt}/{max_attempts}): ").strip()
            try:
                guess = int(user_input)
                break
            except ValueError:
                print("Assistant: That doesn't look like an integer. Please guess a valid number between 1 and 20!")
                
        if guess < secret_number:
            print("Assistant: Too low!")
        elif guess > secret_number:
            print("Assistant: Too high!")
        else:
            print(f"Assistant: Congratulations! You guessed the number {secret_number} correctly in {attempt} tries!")
            return
            
    print(f"Assistant: Game over! The number I was thinking of was {secret_number}.")
