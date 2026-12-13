# Tic Tac Toe

A dependency-free Python console game for two local players. The implementation separates game rules and state from the terminal interface, with input validation, win and draw detection, and iterative round replay.

## Features

- Two-player gameplay on a standard 3 × 3 board.
- Numbered cells and conventional X/O markers.
- Validation of non-numeric, out-of-range and occupied-cell inputs.
- Detection of all eight winning lines and full-board draws.
- Restart rounds without recursive calls; quit at any move with Q.
- Automated regression tests using the standard library.

## Getting started

Python 3.10 or later is recommended. No third-party dependencies are required.

```bash
git clone https://github.com/AmirrezaBah/tic-tac-toe.git
cd tic-tac-toe
python main.py
```

Enter Y to start a round. Player 1 uses X and goes first; Player 2 uses O.

```text
1 | 2 | 3
---------
4 | 5 | 6
---------
7 | 8 | 9
```

Enter the number of an available cell. Invalid moves do not consume a turn. A player wins by placing three matching markers in a row, column or diagonal. If every cell is occupied and neither player has won, the round ends in a draw. Choose Y to play another round or Q during a round to quit.

## Implementation

`GameLogic` owns the board dictionary, current player and result. Available cells are derived from the board rather than maintained as a separate mutable list. Each successful move updates one cell and checks the eight winning combinations before checking for a draw. Moves are rejected after a terminal result.

`GameInitializer` handles console presentation and menu prompts. The entry point manages alternating turns and round replay through loops, allowing the game rules to be tested without interactive input.

## Project structure

| File | Purpose |
| --- | --- |
| `main.py` | Entry point, turn handling and replay loop |
| `game_logic.py` | Board state, move validation and game rules |
| `game_initializer.py` | Console menus and board rendering |
| `art.py` | Original ASCII title artwork |
| `test_game.py` | Automated regression tests |

## Testing

```bash
python -m unittest -v
```

Nine test methods cover all winning lines, second-player victory, a victory on the final available cell, a full-board draw, invalid moves, terminal-state protection, input validation and replay, 1,100 consecutive restarts, and end-of-input handling.

## Scope

This is a local two-player educational game. It does not include an AI opponent, graphical interface, network multiplayer or persistent scores.

## Author

Amirreza Bahmani
