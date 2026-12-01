
def display_rules(replay):
    if replay == False:
        print("Welcome to the 21 Number Game!\n")
        print("A counting game in which players take turns to count numbers from 1 to 21.")
        print("The player who says '21' loses the game.\n")
        print("Let's begin!\n")

def nearest_multiple_of_4(n):
    return n + (4 - n % 4) if n % 4 != 0 else n + 1

def lose():
    print("You said '21'. You lose!")
    print("Better luck next time!\n")

def check(value):
    i = 1
    while i < len(value):
        if int(value[i]) - int(value[i - 1]) != 1:
            print("Invalid input. The numbers must be consecutive.")
            return False
        i += 1
    return True

def play_game(replay):
    display_rules(replay)
    current_number = 0
    while current_number < 21:
        user_input = input("Enter your numbers (separated by spaces): ")
        user_numbers = user_input.split()
        
        if not all(num.isdigit() for num in user_numbers):
            print("Invalid input. Please enter only numbers.")
            continue
        
        if not check(user_numbers):
            continue
        
        last_user_number = int(user_numbers[-1])
        if last_user_number > 21:
            print("Invalid input. You cannot say a number greater than 21.")
            continue
        
        current_number = last_user_number
        if current_number == 21:
            lose()
            break
        
        computer_choice = nearest_multiple_of_4(current_number)
        if computer_choice > 21:
            computer_choice = 21
        
        print(f"Computer says: {computer_choice}")
        current_number = computer_choice
        
        if current_number == 21:
            print("Computer said '21'. You win!")
            break

def main():
    replay = False
    while True:
        play_game(replay)
        replay = True
        replay_input = input("\nDo you want to play again? (yes/no): ").lower()
        if replay_input == "no":
            print("Thank you for playing! Goodbye!")
            exit(0)

main()