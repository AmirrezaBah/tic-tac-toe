winning_combinations = [
    # Rows
    {1, 2, 3},
    {4, 5, 6},
    {7, 8, 9},

    # Columns
    {1, 4, 7},
    {2, 5, 8},
    {3, 6, 9},

    # Diagonals
    {1, 5, 9},
    {3, 5, 7}
]

class GameLogic:
    def __init__(self, dictionary):
        self.continue_game = True
        self.dictionary = dictionary
        self.free_cells = [i for i in range(1, 10)]
        self.cells_player_1 = set()
        self.cells_player_2 = set()

    def place_marker_player_one(self):
        player_one_cell = input('Player 1: Choose a Cell to Place Your Marker'
                                ' (You are $): ')
        if int(player_one_cell) in self.free_cells:
            self.dictionary[int(player_one_cell)] = ' $ '
            self.free_cells.remove(int(player_one_cell))
            self.cells_player_1.add(int(player_one_cell))
            self.reshape_board()
            self.conclude_result()

        else:
            print('Number Unavailable! 😟 Please Try Again!')
            self.place_marker_player_one()

        if self.continue_game:
            self.place_marker_player_two()

    def place_marker_player_two(self):
        player_two_cell = input('Player 2: Choose a Cell to Place Your Marker'
                                ' (You are #): ')
        if int(player_two_cell) in self.free_cells:
            self.cells_player_2.add(int(player_two_cell))
            self.dictionary[int(player_two_cell)] = ' # '
            self.free_cells.remove(int(player_two_cell))
            self.reshape_board()
            self.conclude_result()

        else:
            print('Number Unavailable! 😟 Please Try Again!')
            self.place_marker_player_two()

    def reshape_board(self):
        print("           |           |         ")
        print(f"     {self.dictionary[1]}   |     {self.dictionary[2]}   |     {self.dictionary[3]}   ")
        print("___________|___________|___________")
        print("           |           |         ")
        print(f"     {self.dictionary[4]}   |     {self.dictionary[5]}   |     {self.dictionary[6]}   ")
        print("___________|___________|___________")
        print("           |           |         ")
        print(f"     {self.dictionary[7]}   |     {self.dictionary[8]}   |     {self.dictionary[9]}   ")
        print("           |           |          ")

    def conclude_result(self):
        if self.cells_player_1 in winning_combinations:
            print('Player 1 Wins! 🥳')
            self.continue_game = False

        elif not self.free_cells:
            print("It's a Draw! 🏳️")
            self.continue_game = False

        if self.cells_player_2 in winning_combinations:
            print('Player 2 Wins! 🥳')
            self.continue_game = False
