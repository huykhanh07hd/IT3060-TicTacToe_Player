from random import choice

from game.AI_first_MCTS import check_winner
from game.MCTs.HumanFirst.moves import apply_move, legal_moves

def rollout(position, player):
    while True:
        outcome = check_winner(position)
        if outcome is not None:
            return outcome
        
        move = choice(legal_moves(position))
        position, player = apply_move(position, move, player)
        
        