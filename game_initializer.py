"""Console presentation and menu prompts."""

from art import logo


class GameInitializer:
    def initialize_game(self):
        print(logo)
        print('Tic Tac Toe — two local players, X and O.')
        return input('Start a new game? [y/N]: ').strip().lower() == 'y'

    def display_board(self, board):
        rows = [' | '.join(board[cell] for cell in range(start, start + 3))
                for start in (1, 4, 7)]
        print('\n' + '\n---------\n'.join(rows) + '\n')

    def restart_game(self):
        return input('Play another round? [y/N]: ').strip().lower() == 'y'
