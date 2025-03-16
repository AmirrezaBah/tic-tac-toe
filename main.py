from game_initializer import GameInitializer
from game_logic import GameLogic

game = GameInitializer()
game_logic = GameLogic(dictionary = game.board)

if game.behavior == 'Y':
    game.create_initial_board()
    while game_logic.continue_game:
        game_logic.place_marker_player_one()

    game.restart_game()
    if game.restart == 'Y':
        print("\n" * 20)
        game = GameInitializer()
        game_logic = GameLogic(dictionary=game.board)
    else:
        print('Maybe Another Another Time Then! 😉')

else:
        print('Maybe Some Other Time Then. 😢\n'
              'Have a Nice Day! 😉')
