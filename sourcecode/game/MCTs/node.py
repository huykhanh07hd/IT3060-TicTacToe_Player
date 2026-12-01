from random import choice
from game.MCTs.HumanFirst.moves import apply_move, legal_moves

class Node:
    def __init__(self, position, next_player, parent=None, move=None):
        self.position = position
        self.next_player = next_player
        self.parent = parent
        self.move = move
        self.children = []
        self.available_moves = legal_moves(position)
        self.visits = 0
        self.reward = 0.0
        
    def expand(self):
        move = choice(self.available_moves)
        position, next_player = apply_move(self.position, move, self.next_player)
        child = Node(position, next_player, parent=self, move=move)
        
        self.available_moves.remove(move)
        self.children.append(child)
        return child