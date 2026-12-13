import contextlib
import io
import unittest
from unittest.mock import patch

from game_logic import GameLogic
from main import tic_tac_toe


class GameTests(unittest.TestCase):
    def play(self, moves):
        game = GameLogic()
        for cell in moves:
            game.place_marker(cell)
        return game

    def test_all_winning_lines(self):
        for line in ((1, 2, 3), (4, 5, 6), (7, 8, 9), (1, 4, 7),
                     (2, 5, 8), (3, 6, 9), (1, 5, 9), (3, 5, 7)):
            with self.subTest(line=line):
                other = [cell for cell in range(1, 10) if cell not in line]
                game = self.play([line[0], other[0], line[1], other[1], line[2]])
                self.assertEqual(game.result, 'X')

    def test_second_player_wins(self):
        self.assertEqual(self.play([1, 4, 2, 5, 9, 6]).result, 'O')

    def test_late_win_on_full_board(self):
        self.assertEqual(self.play([1, 2, 3, 4, 5, 6, 8, 7, 9]).result, 'X')

    def test_draw(self):
        self.assertEqual(self.play([1, 2, 3, 5, 4, 6, 8, 7, 9]).result, 'draw')

    def test_invalid_moves_do_not_change_state(self):
        game = self.play([1])
        original = game.board.copy()
        for cell in (0, 10, 1, '2', True, None):
            with self.subTest(cell=cell), self.assertRaises(ValueError):
                game.place_marker(cell)
            self.assertEqual(game.board, original)
            self.assertEqual(game.current_player, 'O')
        self.assertEqual(game.free_cells, list(range(2, 10)))

    def test_no_moves_after_game_over(self):
        game = self.play([1, 4, 2, 5, 3])
        with self.assertRaises(ValueError):
            game.place_marker(6)

    def test_console_invalid_input_and_replay(self):
        moves = ['y', 'abc', '1', '1', '4', '2', '5', '3', 'y', 'q']
        output = io.StringIO()
        with patch('builtins.input', side_effect=moves), contextlib.redirect_stdout(output):
            tic_tac_toe()
        self.assertEqual(output.getvalue().count('Invalid move.'), 2)
        self.assertIn('Player 1 (X) wins!', output.getvalue())
        self.assertEqual(output.getvalue().count('1 | 2 | 3'), 2)

    def test_many_restarts_without_recursion(self):
        moves = ['y'] + ['1', '4', '2', '5', '3', 'y'] * 1100 + ['q']
        with patch('builtins.input', side_effect=moves), contextlib.redirect_stdout(io.StringIO()):
            tic_tac_toe()

    def test_eof_exits_cleanly(self):
        with patch('builtins.input', side_effect=EOFError), contextlib.redirect_stdout(io.StringIO()):
            tic_tac_toe()


if __name__ == '__main__':
    unittest.main()
