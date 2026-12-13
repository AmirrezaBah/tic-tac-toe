"""Entry point for the local two-player console game."""

from game_initializer import GameInitializer
from game_logic import GameLogic


def tic_tac_toe():
    menu = GameInitializer()
    try:
        if not menu.initialize_game():
            return
        while True:
            game = GameLogic()
            menu.display_board(game.board)
            while game.result is None:
                player = 1 if game.current_player == 'X' else 2
                choice = input(f'Player {player} ({game.current_player}), choose a cell (1-9) or Q to quit: ').strip()
                if choice.lower() == 'q':
                    return
                try:
                    cell = int(choice)
                    game.place_marker(cell)
                except ValueError:
                    print('Invalid move. Choose an available cell from 1 to 9.')
                    continue
                menu.display_board(game.board)
            if game.result == 'draw':
                print('Draw!')
            else:
                winner = 1 if game.result == 'X' else 2
                print(f'Player {winner} ({game.result}) wins!')
            if not menu.restart_game():
                return
    except (EOFError, KeyboardInterrupt):
        print('\nGame ended.')
    finally:
        print('Thanks for playing!')


if __name__ == '__main__':
    tic_tac_toe()
