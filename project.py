print("hello Altamash")
import random

def get_choice_name(choice):
    return ["Stone", "Paper", "Scissors"][choice]

def decide_winner(user, computer):
    if user == computer:
        return "It's a draw!"
    elif (user == 0 and computer == 2) or \
         (user == 1 and computer == 0) or \
         (user == 2 and computer == 1):
        return "You win!"
    else:
        return "Computer wins!"

def play_game():
    print("=== Stone Paper Scissors ===")
    print("Enter your choice:")
    print("0 = Stone")
    print("1 = Paper")
    print("2 = Scissors")

    try:
        user_choice = int(input("Your choice (0/1/2): "))
        if user_choice not in [0, 1, 2]:
            print("Invalid input. Please enter 0, 1, or 2.")
            return
    except ValueError:
        print("Please enter a valid number.")
        return

    computer_choice = random.randint(0, 2)

    print(f"\nYou chose: {get_choice_name(user_choice)}")
    print(f"Computer chose: {get_choice_name(computer_choice)}")

    print("\nResult:", decide_winner(user_choice, computer_choice))

if __name__ == "__main__":
    while True:
        play_game()
        again = input("\nPlay again? (y/n): ").lower()
        if again != 'y':
            break
 