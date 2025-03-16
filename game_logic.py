from art import x_mark, o_mark
import random
class GameLogic:
    def __init__(self, dictionary):
        self.continue_game = True
        self.dictionary = dictionary
        self.free_cells = [i for i in range(1, 10)]
    def place_marker(self):
        marker_placer = input('Choose a Cell to Place Your Marker'
                              '(You are X): ')
        self.dictionary[int(marker_placer)] = ' X '

        self.free_cells.remove(int(marker_placer))

        computer_cell = random.choice(self.free_cells)

        self.free_cells.remove(computer_cell)
        print(f'Good Choice! I Will Take {computer_cell}')
