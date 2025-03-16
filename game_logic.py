
import random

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
        self.player_one_cells = set()
        self.player_two_cells = set()
    def place_marker(self):
        if self.free_cells:
            player_one_cell = input('Player 1: Choose a Cell to Place Your Marker'
                                  '(You are X): ')
            self.dictionary[int(player_one_cell)] = ' X '
            self.free_cells.remove(int(player_one_cell))
            self.player_one_cells.add(int(player_one_cell))
            self.reshape_board()
            self.conclude_result()
            try:

                player_two_cell = input('Player 2: Choose a Cell to Place Your Marker'
                                  '(You are O): ')
                self.player_two_cells.add(int(player_two_cell))
                self.dictionary[int(player_two_cell)] = ' O '
                self.free_cells.remove(int(player_two_cell))
                self.reshape_board()
            except IndexError:
                self.continue_game = False
                self.conclude_result()
        else:
            self.continue_game = False
            self.conclude_result()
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
        if any(combo.issubset(self.player_one_cells) for combo in winning_combinations):
            print('Player 1 Win!')
            self.continue_game = False
        elif any(combo.issubset(self.player_two_cells) for combo in winning_combinations):
            print('Player 2 Wins!')
            self.continue_game = False
        else:
            print("It's a Draw!")
        if not self.continue_game:
            print(f'Player 2 Cells: {self.player_two_cells}')
            print(f'Player 1 Cells: {self.player_one_cells}')