from player import Player
import random

# AI Player class inherited from Player class.
class AI_Player(Player):
    def __init__(self, symbol, is_ai=True):
        super().__init__(symbol, is_ai)

    def choose_and_mark_box(self, board_game, boxes_available):
        # Random selection from the available boxes.
        random_selection = random.choice(boxes_available)

        # Place mark in box.
        board_game.place_mark(str(random_selection), self.get_symbol())

        # Remove the number from the box list.
        boxes_available.remove(random_selection)