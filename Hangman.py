import random

words = ["apple", "banana", "mango", "orange", "grapes", "papaya"]

hangman_stages = [
    "  +---+\n  |   |\n      |\n      |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n      |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n  |   |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n /|\\  |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n /|\\  |\n / \\  |\n      |\n========="
]

def display_rules(replay):
    global word
    word = random.choice(words)
    if replay == False:
        print("Welcome to the Hangman Game!\n")
        print("I have selected a word from a list of words.")
        print("You have 5 attempts to guess the word by guessing one letter at a time.\n")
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

def play_game(replay):
    attempts = 5
    guessed_letters = []
    display_rules(replay)
    
    while attempts > 0:
        display_word(word, guessed_letters)
        print(hangman_stages[5 - attempts])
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
    replay = False
    while True:
        play_game(replay)
        replay = input("\nDo you want to play again? (yes/no): ").lower()
        if replay == "yes":
            print("\nStarting a new game!\n")
            replay = True
        elif replay == "no":
            print("Thank you for playing! Goodbye!")
            exit(0)

main()