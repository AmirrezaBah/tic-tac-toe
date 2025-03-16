class GameInitializer:
    def __init__(self, status):
        self.behavior = None
        self.logo = None
        self.board = [" " for _ in range(9)]
        self.initialize_game(stats = status)
    def initialize_game(self, stats):
        with open('asci_art') as file_opened:
            logo = file_opened.read()

        self.logo = logo

        print(f"Greetings User!"
      f" Welcome to the Text-Based Tic-Tac-Toe Game!😉\n{logo}"
              f"Stats:\n"
              f"Total Number of Games Played: {stats.num_of_games}"
              f"Total Number of Wins: {stats.num_of_wins}\n"
              f"Win Rate: {stats.win_rate}\n")

        self.behavior = input("Press Y to initialize a New Game or"
                              " Any Other Key to Terminate the Program: ").upper()


        if self.behavior == 'Y':
            self.create_board()

        else:
            print('Maybe Some Other Time Then. 😢\nHave a Nice Day! 😊')


    def create_board(self):
        print('Initializing New Board \n')
        print("\n")
        print(f"     {self.board[0]}     |     {self.board[1]}     |     {self.board[2]}     ")
        print("           |           |          ")
        print("___________|___________|___________")
        print(f"     {self.board[3]}     |     {self.board[4]}     |     {self.board[5]}     ")
        print("           |           |          ")
        print("___________|___________|___________")
        print(f"     {self.board[6]}     |     {self.board[7]}     |     {self.board[8]}     ")
        print("           |           |          ")
        print("           |           |          ")



