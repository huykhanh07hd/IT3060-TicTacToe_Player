from game.Prepare_MCTS import SIZE, check_winner, print_board, print_guide
from game.MCTs.AiFirst.moves import apply_move, legal_moves
from game.MCTs.mcts import choose_move


def read_human_move(position):
    available_moves = legal_moves(position)
    while True:
        try:
            move = int(input(f"Choose a square (0-{SIZE * SIZE - 1}) > "))
        except ValueError:
            print("Please enter an integer.")
            continue

        if move in available_moves:
            return move
        print("Please choose an empty square.")


def play_game():
    position = [" "] * (SIZE * SIZE)
    turn = "X"
    print_guide()

    while True:
        print_board(position)
        outcome = check_winner(position)
        if outcome is not None:
            if outcome == "X":
                print("AI wins!")
            elif outcome == "O":
                print("You win!")
            else:
                print("It's a tie!")
            return

        if turn == "X":
            move = choose_move(position, turn)
            print(f"AI chooses square {move}.")
        else:
            move = read_human_move(position)

        position, turn = apply_move(position, move, turn)


if __name__ == "__main__":
    play_game()
