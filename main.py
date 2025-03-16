
from game_initializer import GameInitializer
from score_board import ScoreBoard
from game_logic import GameLogic

score_board = ScoreBoard()
game = GameInitializer()
game_logic = GameLogic(dictionary = game.board)

if game.behavior == 'Y':
    game.create_initial_board()
    while game_logic.continue_game:
        game_logic.place_marker()
        game_logic.conclude_result()

else:
        print('Maybe Some Other Time Then. 😢\n'
              'Have a Nice Day! 😉')

