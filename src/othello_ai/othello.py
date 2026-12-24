"""An Othello (Reversi) AI - built from scratch - picks a move by
depth-limited minimax search with alpha-beta pruning, guided by a
heuristic that weighs piece count, mobility, and - most heavily -
control of the board's corners, since Othello's full game tree is
far too large to search to the end the way a tic-tac-toe AI can.

## Why a legal move must actually flip something

In Othello, placing a disc is only legal at an empty square from
which at least one straight line (in any of the 8 directions) runs
through one or more opponent discs and ends on another of the
player's own discs - that whole line of opponent discs then flips.
A square that wouldn't flip anything in any direction isn't a legal
move at all, even if it's empty: finding every flippable line per
candidate square, in every direction, is the core of move
generation and board updating alike.

## Why corners matter more than raw piece count

A corner disc can never be flipped, since no line of opponent discs
can ever surround it from both sides - owning a corner is a
permanent, unshakeable advantage, unlike most other squares whose
ownership can flip back and forth many times across a game. The
heuristic weighs corners far more heavily than the simple
difference in disc count, which can be actively misleading in the
early-to-mid game (a large piece-count lead can evaporate in one
move if it isn't backed by stable, hard-to-flip positions).

## Why the search is depth-limited rather than exhaustive

Othello's game tree is vastly larger than tic-tac-toe's, so
exploring it fully isn't tractable - minimax instead searches only
a fixed number of moves ahead and falls back to the heuristic
evaluation at that depth, trading a guarantee of optimal play (which
isn't achievable in reasonable time) for a strong, directionally
correct estimate of each move's value.
"""

from __future__ import annotations

__all__ = ["initial_board", "legal_moves", "apply_move", "best_move"]

_DIRECTIONS = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]

_CORNER_WEIGHT = 25
_MOBILITY_WEIGHT = 5
_CORNERS = [(0, 0), (0, 7), (7, 0), (7, 7)]


def initial_board():
    board = [[None] * 8 for _ in range(8)]
    board[3][3], board[4][4] = "O", "O"
    board[3][4], board[4][3] = "X", "X"
    return board


def _other(player):
    return "O" if player == "X" else "X"


def _flips_in_direction(board, row, col, player, dr, dc):
    opponent = _other(player)
    r, c = row + dr, col + dc
    flips = []
    while 0 <= r < 8 and 0 <= c < 8 and board[r][c] == opponent:
        flips.append((r, c))
        r, c = r + dr, c + dc
    if flips and 0 <= r < 8 and 0 <= c < 8 and board[r][c] == player:
        return flips
    return []


def _all_flips(board, row, col, player):
    flips = []
    for dr, dc in _DIRECTIONS:
        flips.extend(_flips_in_direction(board, row, col, player, dr, dc))
    return flips


def legal_moves(board, player):
    moves = []
    for r in range(8):
        for c in range(8):
            if board[r][c] is None and _all_flips(board, r, c, player):
                moves.append((r, c))
    return moves


def apply_move(board, player, move):
    """Returns a new board with `player`'s disc placed at `move`
    and every flipped line updated."""
    row, col = move
    flips = _all_flips(board, row, col, player)
    new_board = [row_values[:] for row_values in board]
    new_board[row][col] = player
    for fr, fc in flips:
        new_board[fr][fc] = player
    return new_board


def _evaluate(board, player):
    opponent = _other(player)
    piece_diff = sum(row.count(player) for row in board) - sum(row.count(opponent) for row in board)
    mobility_diff = len(legal_moves(board, player)) - len(legal_moves(board, opponent))
    corner_diff = sum(1 for r, c in _CORNERS if board[r][c] == player) - sum(
        1 for r, c in _CORNERS if board[r][c] == opponent
    )
    return piece_diff + _MOBILITY_WEIGHT * mobility_diff + _CORNER_WEIGHT * corner_diff


def _minimax(board, player, maximizing_player, depth, alpha, beta):
    moves = legal_moves(board, player)

    if depth == 0 or (not moves and not legal_moves(board, _other(player))):
        return _evaluate(board, maximizing_player)

    if not moves:
        return _minimax(board, _other(player), maximizing_player, depth - 1, alpha, beta)

    is_maximizing = player == maximizing_player
    best = float("-inf") if is_maximizing else float("inf")

    for move in moves:
        new_board = apply_move(board, player, move)
        score = _minimax(new_board, _other(player), maximizing_player, depth - 1, alpha, beta)
        if is_maximizing:
            best = max(best, score)
            alpha = max(alpha, best)
        else:
            best = min(best, score)
            beta = min(beta, best)
        if alpha >= beta:
            break

    return best


def best_move(board, player, depth=3):
    """Returns the best `(row, col)` move for `player`, searched
    `depth` plies ahead, or `None` if `player` has no legal move."""
    moves = legal_moves(board, player)
    if not moves:
        return None

    best_score = float("-inf")
    chosen = moves[0]

    for move in moves:
        new_board = apply_move(board, player, move)
        score = _minimax(new_board, _other(player), player, depth - 1, float("-inf"), float("inf"))
        if score > best_score:
            best_score = score
            chosen = move

    return chosen
