from game_initializer import GameInitializer
from score_board import ScoreBoard
from game_logic import GameLogic

score_board = ScoreBoard()
game = GameInitializer(status = score_board)
game_logic = GameLogic(dictionary = game.board)