from othello_ai import apply_move, best_move, initial_board, legal_moves


class TestInitialPosition:
    def test_the_classic_opening_has_exactly_the_four_known_legal_moves(self):
        board = initial_board()
        moves = sorted(legal_moves(board, "X"))
        assert moves == sorted([(2, 3), (3, 2), (4, 5), (5, 4)])


class TestApplyMove:
    def test_placing_a_disc_flips_the_sandwiched_opponent_line(self):
        board = initial_board()
        new_board = apply_move(board, "X", (2, 3))
        assert new_board[3][3] == "X"
        assert new_board[2][3] == "X"

    def test_disc_counts_after_the_first_move_match_the_known_outcome(self):
        board = initial_board()
        new_board = apply_move(board, "X", (2, 3))
        x_count = sum(row.count("X") for row in new_board)
        o_count = sum(row.count("O") for row in new_board)
        assert (x_count, o_count) == (4, 1)


class TestFullGameSimulation:
    def test_disc_count_is_conserved_across_a_full_simulated_game(self):
        """Every move adds exactly one new disc to the board (the
        placed disc) plus however many are flipped (which were
        already on the board) - so total discs should always equal
        moves played plus the 4 starting discs, never more."""
        board = initial_board()
        current = "X"
        total_moves = 0
        no_move_streak = 0

        while no_move_streak < 2:
            moves_available = legal_moves(board, current)
            if moves_available:
                move = best_move(board, current, depth=2)
                board = apply_move(board, current, move)
                total_moves += 1
                no_move_streak = 0
            else:
                no_move_streak += 1
            current = "O" if current == "X" else "X"

        total_discs = sum(row.count("X") + row.count("O") for row in board)
        assert total_discs == total_moves + 4
        assert total_discs <= 64

    def test_best_move_returns_none_when_no_legal_move_exists(self):
        full_board = [["X"] * 8 for _ in range(8)]
        assert best_move(full_board, "O", depth=1) is None
