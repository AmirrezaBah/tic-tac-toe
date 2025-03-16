from art import x_mark, o_mark
import random
class GameLogic:
    def __init__(self, dictionary):
        self.continue_game = True
        self.dictionary = dictionary
        self.free_cells = [i for i in range(1, 10)]
        self.player_cells = {}
        self.computer_cells = {}
    def place_marker(self):
        if self.free_cells:
            marker_placer = input('Choose a Cell to Place Your Marker'
                                  '(You are X): ')
            self.dictionary[int(marker_placer)] = ' X '
            self.free_cells.remove(int(marker_placer))
            try:

                computer_cell = random.choice(self.free_cells)
                self.dictionary[computer_cell] = ' O '
                self.free_cells.remove(computer_cell)
                print(f'Good Choice! I Will Take {computer_cell}')
                self.reshape_board()
            except IndexError:
                self.continue_game = False
                print('Finish')
        else:
            self.continue_game = False
            print('Finish')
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


