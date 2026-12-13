import pytest
from game import TicTacToe


def test_new_game_starts_with_empty_board_and_x():
    game = TicTacToe()
    assert game.board == [" "] * 9
    assert game.current_player == "X"
    assert game.winner is None


def test_valid_move_changes_board_and_player():
    game = TicTacToe()
    game.make_move(1)
    assert game.board[0] == "X"
    assert game.current_player == "O"


@pytest.mark.parametrize("position", [0, 10, -1])
def test_out_of_range_move_is_rejected(position):
    game = TicTacToe()
    with pytest.raises(ValueError):
        game.make_move(position)


def test_non_integer_move_is_rejected():
    game = TicTacToe()
    with pytest.raises(ValueError):
        game.make_move("1")


def test_occupied_position_is_rejected():
    game = TicTacToe()
    game.make_move(1)
    with pytest.raises(ValueError):
        game.make_move(1)


def test_row_win_is_detected():
    game = TicTacToe()
    for move in [1, 4, 2, 5, 3]:
        game.make_move(move)
    assert game.winner == "X"


def test_column_win_is_detected():
    game = TicTacToe()
    for move in [1, 2, 4, 5, 7]:
        game.make_move(move)
    assert game.winner == "X"


def test_diagonal_win_is_detected():
    game = TicTacToe()
    for move in [1, 2, 5, 3, 9]:
        game.make_move(move)
    assert game.winner == "X"


def test_draw_is_detected():
    game = TicTacToe()
    # This sequence fills the board without creating a winning line.
    for move in [1, 2, 3, 5, 4, 6, 8, 7, 9]:
        game.make_move(move)
    assert game.winner is None
    assert game.is_draw()


def test_reset_restores_initial_state():
    game = TicTacToe()
    game.make_move(5)
    game.reset()
    assert game.board == [" "] * 9
    assert game.current_player == "X"
    assert game.winner is None


def test_move_after_win_is_rejected():
    game = TicTacToe()
    for move in [1, 4, 2, 5, 3]:
        game.make_move(move)
    with pytest.raises(ValueError):
        game.make_move(6)
