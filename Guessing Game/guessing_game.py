import random

def guessing_game():
    print("🎯 Welcome to the Number Guessing Game!")
    
    # Generate random number between 1 and 100
    number = random.randint(1, 100)
    
    attempts = 0
    
    while True:
        try:
            guess = int(input("Enter your guess (1-100): "))
            attempts += 1

            if guess > number:
                print("📉 Too high! Try again.")
            elif guess < number:
                print("📈 Too low! Try again.")
            else:
                print(f"🎉 Correct! You guessed it in {attempts} attempts.")
                break

        except ValueError:
            print("❌ Please enter a valid number!")

# Run the game
guessing_game()