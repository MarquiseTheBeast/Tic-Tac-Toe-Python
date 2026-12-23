# Player class.
class Player:
    def __init__(self, symbol, is_ai=False):
        self.__symbol = symbol
        self.__is_the_player_an_ai = is_ai

    # Return player symbol.
    def get_symbol(self):
        return self.__symbol

    # Return whether the player is an AI.
    def is_player_ai(self):
        return self.__is_the_player_an_ai

    