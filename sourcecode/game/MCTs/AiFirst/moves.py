from game.Prepare_MCTS import check_winner



def legal_moves(position):
    if check_winner(position) is not None:
        return []

    return [ i  for i in range(len(position)) if position[i] == " "]

def apply_move(position, move, player):
    if move not in legal_moves(position):
        raise ValueError(f"Illegal move: {move}")

    next_pos = position.copy()
    next_pos[move] = player
    next_player = "O" if player == "X" else "X"
    return next_pos, next_player
