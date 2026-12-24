"""Othello/Reversi AI via minimax with corner-weighted heuristic, built from scratch."""

from .othello import apply_move, best_move, initial_board, legal_moves

__version__ = "0.1.0"

__all__ = ["initial_board", "legal_moves", "apply_move", "best_move"]
