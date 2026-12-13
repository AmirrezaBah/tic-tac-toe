"""Rules and state for a two-player Tic Tac Toe game."""

WINNING_COMBINATIONS = (
    (1, 2, 3), (4, 5, 6), (7, 8, 9),
    (1, 4, 7), (2, 5, 8), (3, 6, 9),
    (1, 5, 9), (3, 5, 7),
)


class GameLogic:
    def __init__(self):
        self.board = {cell: str(cell) for cell in range(1, 10)}
        self.current_player = 'X'
        self.result = None

    @property
    def free_cells(self):
        return [cell for cell, marker in self.board.items() if marker == str(cell)]

    def conclude_result(self):
        for marker in ('X', 'O'):
            if any(all(self.board[cell] == marker for cell in line)
                   for line in WINNING_COMBINATIONS):
                return marker
        return 'draw' if not self.free_cells else None

    def place_marker(self, cell):
        if self.result is not None:
            raise ValueError('This round is already over.')
        if type(cell) is not int or cell not in self.free_cells:
            raise ValueError('Choose an available cell from 1 to 9.')
        self.board[cell] = self.current_player
        self.result = self.conclude_result()
        if self.result is None:
            self.current_player = 'O' if self.current_player == 'X' else 'X'
        return self.result
