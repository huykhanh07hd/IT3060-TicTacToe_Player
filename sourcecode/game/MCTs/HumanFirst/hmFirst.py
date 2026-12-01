from game.AI_first_MCTS import SIZE, check_winner, print_board, print_guide
from game.MCTs.HumanFirst.moves import apply_move, legal_moves
from game.MCTs.mcts import choose_move


def read_human_move(position):
    available_moves = legal_moves(position)
    while True:
        try:
            move = int(input(f"Choose a square (0-{SIZE * SIZE - 1}) > "))
        except ValueError:
            print("Enter a whole number.")
            continue

        if move in available_moves:
            return move
        print("Choose an empty square within the board.")


def play_game():
    position = [" "] * (SIZE * SIZE)
    turn = "X"
    print_guide()

    while True:
        print_board(position)
        outcome = check_winner(position)
        if outcome is not None:
            print({"X": "You win.", "O": "AI wins.", "Tie": "Draw."}[outcome])
            return

        if turn == "X":
            move = read_human_move(position)
        else:
            move = choose_move(position, turn)
            print(f"AI plays square {move}.")

        position, turn = apply_move(position, move, turn)


if __name__ == "__main__":
    play_game()