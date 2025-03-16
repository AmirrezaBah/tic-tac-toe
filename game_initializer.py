from art import logo
class GameInitializer:
    def __init__(self):
        self.behavior = None
        self.logo = None
        self.restart = None
        self.board = { i : f" {i} " for i in range(1, 10)}
        self.initialize_game()
    def initialize_game(self):

        self.logo = logo

        print(f"Greetings User!"
      f" Welcome to the Text-Based Tic-Tac-Toe Game!😉\n{logo}")

        self.behavior = input("Press Y to initialize a New Game or"
                              " Any Other Key to Terminate the Program: ").upper()


    def create_initial_board(self):
        print('Initializing New Board \n')
        print("           |           |         ")
        print(f"     {self.board[1]}   |     {self.board[2]}   |     {self.board[3]}   ")
        print("___________|___________|___________")
        print("           |           |         ")
        print(f"     {self.board[4]}   |     {self.board[5]}   |     {self.board[6]}   ")
        print("___________|___________|___________")
        print("           |           |         ")
        print(f"     {self.board[7]}   |     {self.board[8]}   |     {self.board[9]}   ")
        print("           |           |          ")

    def restart_game(self):
        want_to_restart = input('Would You Like to Restart the Game? 😊\n'
                                'Please Type Y for Yes and Any Other Key for No: ').upper()
        self.restart = want_to_restart