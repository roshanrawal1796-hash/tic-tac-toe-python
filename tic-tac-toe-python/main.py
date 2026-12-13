from game import TicTacToe


def play_game():
    game = TicTacToe()
    print("\n=== TIC-TAC-TOE ===")
    print("Choose a position from 1 to 9.")

    while game.winner is None and not game.is_draw():
        game.display_board()
        print("Player", game.current_player, "it's your turn.")

        choice = input("Enter position (1-9): ").strip()

        try:
            position = int(choice)
            game.make_move(position)
        except ValueError as error:
            print("Invalid move:", error)

    game.display_board()

    if game.winner:
        print("Congratulations! Player", game.winner, "wins!")
    else:
        print("It's a draw!")


def main():
    while True:
        play_game()
        again = input("Play again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
