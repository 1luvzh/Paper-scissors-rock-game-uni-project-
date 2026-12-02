import random

def rps_game():
    choices = ['rock', 'paper', 'scissors']
    player_score = 0
    computer_score = 0
    ties = 0

    print("=== Welcome to Rock-Paper-Scissors Game ===")
    print("Type 'rock', 'paper', or 'scissors' to play.")
    print("Type 'quit' or 'exit' to end the game.\n")

    while True:
        user_input = input("Enter your choice: ").strip().lower()

        if user_input in ['quit', 'exit']:
            print("\nThanks for playing!")
            print(f"Final Score - You: {player_score} | Computer: {computer_score} | Ties: {ties}")
            break

        if user_input not in choices:
            print("Invalid input! Please choose 'rock', 'paper', or 'scissors'.\n")
            continue

        computer_choice = random.choice(choices)
        print(f"Computer chose: {computer_choice}")

        if user_input == computer_choice:
            print("Result: It's a tie!")
            ties += 1
        elif (user_input == 'rock' and computer_choice == 'scissors') or \
             (user_input == 'scissors' and computer_choice == 'paper') or \
             (user_input == 'paper' and computer_choice == 'rock'):
            print("Result: You win this round!")
            player_score += 1
        else:
            print("Result: Computer wins this round!")
            computer_score += 1

        print(f"Scoreboard -> You: {player_score} | Computer: {computer_score} | Ties: {ties}\n")

if __name__ == "__main__":
    rps_game()