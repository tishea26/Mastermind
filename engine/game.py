
class Game:
    def __init__(self, colors, facile, activated_help):
        self.colors = colors
        self.facile = facile
        self.activated_help = activated_help

        self.history = []
        self.turn = 1
        self.error_message = None

    def add_guess(self, proposition, result):
        self.history.append((proposition, result))
        self.turn += 1

    def set_error(self, message):
        self.error_message = message

    def clear_error(self):
        self.error_message = None

    def set_helper(self, helper):
        self.activated_help = helper
        