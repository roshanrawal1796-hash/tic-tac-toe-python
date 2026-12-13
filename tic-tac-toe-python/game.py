class TicTacToe:
    """Manage the rules and state of a two-player Tic-Tac-Toe game."""

    WINNING_COMBINATIONS = (
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  # Rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  # Columns
        (0, 4, 8), (2, 4, 6),             # Diagonals
    )

    def __init__(self):
        self.board = [" "] * 9
        self.current_player = "X"
        self.winner = None

    def make_move(self, position):
        """Place the current player's mark in a position from 1 to 9."""
        if not isinstance(position, int) or isinstance(position, bool):
            raise ValueError("Position must be an integer from 1 to 9.")

        if position < 1 or position > 9:
            raise ValueError("Position must be between 1 and 9.")

        if self.winner is not None or self.is_draw():
            raise ValueError("The game is already over.")

        index = position - 1

        if self.board[index] != " ":
            raise ValueError("That position is already occupied.")

        self.board[index] = self.current_player
        self.winner = self._find_winner()

        if self.winner is None and not self.is_draw():
            self.current_player = "O" if self.current_player == "X" else "X"

    def _find_winner(self):
        for a, b, c in self.WINNING_COMBINATIONS:
            mark = self.board[a]
            if mark != " " and mark == self.board[b] == self.board[c]:
                return mark
        return None

    def is_draw(self):
        return self.winner is None and all(cell != " " for cell in self.board)

    def display_board(self):
        cells = [str(i + 1) if value == " " else value
                 for i, value in enumerate(self.board)]
        print()
        print(" " + " | ".join(cells[0:3]))
        print("---+---+---")
        print(" " + " | ".join(cells[3:6]))
        print("---+---+---")
        print(" " + " | ".join(cells[6:9]))
        print()

    def reset(self):
        """Start a fresh game."""
        self.board = [" "] * 9
        self.current_player = "X"
        self.winner = None
