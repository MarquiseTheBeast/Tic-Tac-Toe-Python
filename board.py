# Constant symbols.
PLAYER1_SYMBOL = 'X'
PLAYER2_SYMBOL = 'O'

# Board class
class Board:
    def __init__(self):
        # Create the board in a 2D list.
        self.__board = [['1', '2', '3'],
                        ['4', '5', '6'],
                        ['7', '8', '9']]

    # Print the Tic-Tac-Toe board.
    def print_board(self):
        print(f'\n| {self.__board[0][0]} | {self.__board[0][1]} | {self.__board[0][2]} |')  # [1, 2, 3]
        print('|-----------|')
        print(f'| {self.__board[1][0]} | {self.__board[1][1]} | {self.__board[1][2]} |')    # [4, 5, 6]
        print('|-----------|')
        print(f'| {self.__board[2][0]} | {self.__board[2][1]} | {self.__board[2][2]} |\n')  # [7, 8, 9]

    # Place mark in selected box. 
    def place_mark(self, selected_box, mark):
        # Loop through each row and column until the selected box is found before placing the mark in the box.
        for row in range(len(self.__board)):
            is_set = False
            for col in range(len(self.__board[row])):
                if str(selected_box) == self.__board[row][col]:
                    self.__board[row][col] = mark
                    is_set = True
                    break
            if is_set:
                break

    # Check if a current box is already fillex with 'X' or 'O'.
    # Returns True if found, or False. 
    def check_if_box_is_used(self, selected_box):
        if selected_box == '1':
            if self.__board[0][0] == PLAYER1_SYMBOL or self.__board[0][0] == PLAYER2_SYMBOL:
                return True
        elif selected_box == '2':
            if self.__board[0][1] == PLAYER1_SYMBOL or self.__board[0][1] == PLAYER2_SYMBOL:
                return True
        elif selected_box == '3':
            if self.__board[0][2] == PLAYER1_SYMBOL or self.__board[0][2] == PLAYER2_SYMBOL:
                return True
        elif selected_box == '4':
            if self.__board[1][0] == PLAYER1_SYMBOL or self.__board[1][0] == PLAYER2_SYMBOL:
                return True
        elif selected_box == '5':
            if self.__board[1][1] == PLAYER1_SYMBOL or self.__board[1][1] == PLAYER2_SYMBOL:
                return True
        elif selected_box == '6':
            if self.__board[1][2] == PLAYER1_SYMBOL or self.__board[1][2] == PLAYER2_SYMBOL:
                return True
        elif selected_box == '7':
            if self.__board[2][0] == PLAYER1_SYMBOL or self.__board[2][0] == PLAYER2_SYMBOL:
                return True
        elif selected_box == '8':
            if self.__board[2][1] == PLAYER1_SYMBOL or self.__board[2][1] == PLAYER2_SYMBOL:
                return True
        elif selected_box == '9':
            if self.__board[2][2] == PLAYER1_SYMBOL or self.__board[2][2] == PLAYER2_SYMBOL:
                return True
        return False

    # Return all the available current boxes.
    def get_all_available_boxes(self):
        # List for storing the current available boxes.
        boxes_available = []

        for row in range(len(self.__board)):
            for col in range(len(self.__board[row])):
                current_box = self.__board[row][col]
                if current_box == 'X' or current_box == 'O':
                    continue
                else:
                    boxes_available.append(int(current_box))

        # Return the list.
        return boxes_available

    # Checks if any three mathcing marks.
    # If three matching marks exist, then return True.
    def check_for_any_three_marks_in_a_row(self):

        # ===== Below is checking Player 1 for any three matching marks ===== #

        if self.__board[0][0] == PLAYER1_SYMBOL and self.__board[0][1] == PLAYER1_SYMBOL and self.__board[0][2] == PLAYER1_SYMBOL:
            return True
        elif self.__board[1][0] == PLAYER1_SYMBOL and self.__board[1][1] == PLAYER1_SYMBOL and self.__board[1][2] == PLAYER1_SYMBOL:
            return True
        elif self.__board[2][0] == PLAYER1_SYMBOL and self.__board[2][1] == PLAYER1_SYMBOL and self.__board[2][2] == PLAYER1_SYMBOL:
            return True
        elif self.__board[0][0] == PLAYER1_SYMBOL and self.__board[1][0] == PLAYER1_SYMBOL and self.__board[2][0] == PLAYER1_SYMBOL:
            return True
        elif self.__board[0][1] == PLAYER1_SYMBOL and self.__board[1][1] == PLAYER1_SYMBOL and self.__board[2][1] == PLAYER1_SYMBOL:
            return True
        elif self.__board[0][2] == PLAYER1_SYMBOL and self.__board[1][2] == PLAYER1_SYMBOL and self.__board[2][2] == PLAYER1_SYMBOL:
            return True
        elif self.__board[0][0] == PLAYER1_SYMBOL and self.__board[1][1] == PLAYER1_SYMBOL and self.__board[2][2] == PLAYER1_SYMBOL:
            return True
        elif self.__board[0][2] == PLAYER1_SYMBOL and self.__board[1][1] == PLAYER1_SYMBOL and self.__board[2][0] == PLAYER1_SYMBOL:
            return True

        # ===== Below is the same as above except with Player 2 ===== #

        if self.__board[0][0] == PLAYER2_SYMBOL and self.__board[0][1] == PLAYER2_SYMBOL and self.__board[0][2] == PLAYER2_SYMBOL:
            return True
        elif self.__board[1][0] == PLAYER2_SYMBOL and self.__board[1][1] == PLAYER2_SYMBOL and self.__board[1][2] == PLAYER2_SYMBOL:
            return True
        elif self.__board[2][0] == PLAYER2_SYMBOL and self.__board[2][1] == PLAYER2_SYMBOL and self.__board[2][2] == PLAYER2_SYMBOL:
            return True
        elif self.__board[0][0] == PLAYER2_SYMBOL and self.__board[1][0] == PLAYER2_SYMBOL and self.__board[2][0] == PLAYER2_SYMBOL:
            return True
        elif self.__board[0][1] == PLAYER2_SYMBOL and self.__board[1][1] == PLAYER2_SYMBOL and self.__board[2][1] == PLAYER2_SYMBOL:
            return True
        elif self.__board[0][2] == PLAYER2_SYMBOL and self.__board[1][2] == PLAYER2_SYMBOL and self.__board[2][2] == PLAYER2_SYMBOL:
            return True
        elif self.__board[0][0] == PLAYER2_SYMBOL and self.__board[1][1] == PLAYER2_SYMBOL and self.__board[2][2] == PLAYER2_SYMBOL:
            return True
        elif self.__board[0][2] == PLAYER2_SYMBOL and self.__board[1][1] == PLAYER2_SYMBOL and self.__board[2][0] == PLAYER2_SYMBOL:
            return True

        # Return False if no matching marks are found.
        return False