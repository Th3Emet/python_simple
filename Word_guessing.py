import random

# Game for guessing a word from a list of words. The player then guess the letters one at a time. The player has 7 attempts to guess the correct word. After each guess, the program will provide feedback on whether the guess is correct or not.
# Correct letters will be revealed in the word, while incorrect letters will be counted as attempts. The game ends when the player either guesses the word correctly or runs out of attempts. Note that the player does not lose an attempt for guessing a letter that has already been guessed or correct.

# list of words to choose from
words = ["python", "programming", "computer", "science", "algorithm", "function", "variable", "loop", "condition", "data"]
word = random.choice(words)

# function to display the rules of the game
def display_rules():
    print("I have selected a word from a list of words.")
    print("You have 7 attempts to guess the word by guessing one letter at a time.\n")
    print("After each guess, I will reveal the correct letters in the word and count incorrect letters as attempts.\n")
    print("Let's begin!\n")

def display_word(word, guessed_letters):
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter
        else:
            display += "_"
    print("Word: " + " ".join(display))

def play_game():
    attempts = 7
    guessed_letters = []
    display_rules()
    
    while attempts > 0:
        display_word(word, guessed_letters)
        guess = input("Guess a letter: ").lower()
        
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue
        
        if guess in guessed_letters:
            print(f"You have already guessed the letter '{guess}'. Try again.")
            continue
        
        guessed_letters.append(guess)
        
        if guess in word:
            print(f"Good job! The letter '{guess}' is in the word.")
        else:
            attempts -= 1
            print(f"Sorry, the letter '{guess}' is not in the word. You have {attempts} attempts left.")
        
        if all(letter in guessed_letters for letter in word):
            print(f"Congratulations! You've guessed the word '{word}' correctly!")
            break
    else:
        print(f"Game over! You've run out of attempts. The word was '{word}'.")


def main():
    while True:
        play_game()

        replay = input("\nDo you want to play again? (yes/no): ").lower()

        if replay == "yes":
            print("\nStarting a new game!\n")
        elif replay == "no":
            print("Thank you for playing! Goodbye!")
            exit(0)
        else:
            print("Please enter 'yes' or 'no'.")


# Start the game
main()