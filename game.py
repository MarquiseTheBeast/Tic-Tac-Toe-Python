from board import Board

# Main game function.
def tic_tac_toe_game(player1, player2):
    # Creating the Board object. 
    board_game = Board()

    # Start off turn with player 1.
    who_turn = player1

    # Get all the available boxes in a list.
    boxes_available = board_game.get_all_available_boxes()

    # Loop until game is finished.
    game_running = True
    while game_running:
        # Print board of available boxes.
        board_game.print_board()
        print(f"Boxes available: {boxes_available}")

        # Check who turn it is. 
        if who_turn == player1:
            print(f"\nPlayer 1 turn.")
            box_selection(player1, board_game, boxes_available)
        elif who_turn == player2:
            print(f"\n{"Player 2" if not player2.is_player_ai() else "AI"} turn.")

            # Checking to make sure if the player is/isn't an AI player. 
            if not player2.is_player_ai():
                box_selection(player2, board_game, boxes_available)
            else:
                # AI automatically choosing a box on its own.
                player2.choose_and_mark_box(board_game, boxes_available)

        # Checks if any three marks in a row exist or if there's no more available boxes. If true, then the game ends. 
        has_game_ended = check_if_game_over(player1, player2, who_turn, board_game, boxes_available)

        if has_game_ended:
            game_running = False
            print("Exiting...")
        else: 
            # After player 1 turn, switch to player 2. Same with player 2 switching back to player 1.
            if who_turn == player1:
                who_turn = player2
            elif who_turn == player2: 
                who_turn = player1

def box_selection(current_player, board_game, boxes_available):
    # Loop until valid.
    is_valid = False
    while not is_valid:
        try:
            # Prompt user to select a number box.
            selection_input = int(input("Select a number box: "))

            if selection_input >= 1 and selection_input <= 9:
                # Check to make sure the selected box isn't already used. 
                is_box_used = board_game.check_if_box_is_used(str(selection_input))

                if not is_box_used:
                    # Place mark in box on the board. 
                    board_game.place_mark(str(selection_input), current_player.get_symbol())

                    # Remove box selection number from list.
                    boxes_available.remove(selection_input)
                    is_valid = True
                else:
                    print("Box is already used. Please try again and select a box that is not used.")
            else:
                print("Input out of range. Try again.")
        except ValueError:
            print("Invalid input selection. Please try again.")

# Checks if any three marks in a row exist or if all boxes are filled with no matching three marks.
# If True, then the game ends.
def check_if_game_over(player1, player2, who_turn, board_game, boxes_available):
    # Checks if any three marks in a row exist.
    does_three_marks_in_a_row_exist = board_game.check_for_any_three_marks_in_a_row()

    if does_three_marks_in_a_row_exist:
        board_game.print_board()

        # Print the player that has won the game.
        if who_turn == player1:
            print("Player 1 has won the game.")
        elif who_turn == player2:
            print(f"{"Player 2" if not player2.is_player_ai() else "AI"} has won the game.")
        return True
    elif len(boxes_available) == 0:
        print("Game ended. Nobody won.")
        return True
        
    return False