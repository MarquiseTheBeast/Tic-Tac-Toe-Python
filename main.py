from player import Player
from ai_player import AI_Player
import game

# Constant choices.
PLAYER_VS_AI_SELECTION = 1
PLAYER_VS_PLAYER_SELECTION = 2
EXIT_SELECTION = 3

# Constant symbols.
PLAYER1_SYMBOL = 'X'
PLAYER2_SYMBOL = 'O'

def main():
    while True:
        try:
            # Display selection menu.
            display_menu()
            
            user_input = int(input("Select a choice: "))

            # Check user input choice.
            if user_input == PLAYER_VS_AI_SELECTION:
                # Create Player 1 object and Player 2 AI object before setting up the game.
                player1 = Player(PLAYER1_SYMBOL)
                player2_AI = AI_Player(PLAYER2_SYMBOL)
                game.tic_tac_toe_game(player1, player2_AI)
                break
            elif user_input == PLAYER_VS_PLAYER_SELECTION:
                # Create Player 1 object and Player 2 object before setting up the game.
                player1 = Player(PLAYER1_SYMBOL)
                player2 = Player(PLAYER2_SYMBOL)
                game.tic_tac_toe_game(player1, player2)
                break
            elif user_input == EXIT_SELECTION:
                print("Goodbye!")
                break
        except ValueError:
            print("Error: Invalid input. Please try again.\n")

# Display selection menu of choices.
def display_menu():
    print("Welcome to Tic-Tae-Toe!\nSelect an option:\n"
    "1. Player vs AI\n"
    "2. Player vs Player\n"
    "3. Exit\n")

if __name__ == '__main__':
    main()