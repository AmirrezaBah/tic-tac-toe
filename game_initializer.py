class GameInitializer:
    def __init__(self, status):
        self.behavior = None
        self.logo = None
        self.initialize_game(stats = status)
    def initialize_game(self, stats):
        with open('asci_art') as file_opened:
            logo = file_opened.read()

        self.logo = logo

        self.behavior = input(f"Greetings User!"
      f" Welcome to the Text-Based Tic-Tac-Toe Game!😉\n{logo}"
      f"Ready to Play? Enter Y to Play / Any Other Key to Terminate the Program: ").upper()

        return self.behavior

