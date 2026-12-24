# othello-ai

An Othello (Reversi) AI - built entirely from scratch - picks a
move by depth-limited minimax search with alpha-beta pruning,
guided by a heuristic weighing piece count, mobility, and -
heaviest of all - corner control.

## Decisions worth knowing

- **A legal move must actually flip something**: placing a disc is
  only legal where at least one straight line in some direction
  runs through opponent discs and ends on the player's own disc -
  an empty square that wouldn't flip anything isn't a legal move,
  even though it's empty.
- **Corners are weighted far above raw piece count**: a corner disc
  can never be flipped, since no opponent line can surround it from
  both sides, making it a permanent advantage unlike most other
  squares. A large piece-count lead that isn't backed by stable
  positions can evaporate in one move, so the heuristic reflects
  that corners matter more.
- **Depth-limited, not exhaustive, search**: Othello's game tree is
  far too large to fully explore the way tic-tac-toe's can be, so
  minimax searches a fixed number of plies ahead and falls back to
  the heuristic evaluation there, trading a guarantee of optimal
  play for a strong, directionally correct estimate.

## Usage

```python
from othello_ai import initial_board, best_move, apply_move

board = initial_board()
move = best_move(board, "X", depth=3)
board = apply_move(board, "X", move)
```

## Tests

`pytest` (5 tests, including the classic opening's exactly 4 known
legal moves and disc-count conservation across a full simulated
game) plus an end-to-end demo: a complete self-played game from the
starting position through to a natural end, and a corner-capture
scenario confirming the flip logic.

- `test_disc_count_is_conserved_across_a_full_simulated_game` is
  the strongest available correctness check - every move adds
  exactly one new disc plus however many were flipped (already on
  the board), so total discs must always equal moves played plus
  the 4 starting discs, verified across an entire game to its
  natural end.

## Known limitations

- Not a solved game like tic-tac-toe - this AI plays strong
  heuristic-guided moves within its search depth, not provably
  optimal ones; Othello itself has no known complete solution for
  the full 8x8 board.
- The heuristic's weights (corner, mobility, piece count) are fixed
  constants rather than tuned against real game data - a reasonable
  general-purpose balance, not a professionally calibrated one.
