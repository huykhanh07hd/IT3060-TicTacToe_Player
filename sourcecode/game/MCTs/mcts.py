from math import log, sqrt

from game.MCTs.node import Node
from game.MCTs.HumanFirst.rollout import rollout


def uct_score(child, exploration):
    average_reward = child.reward / child.visits
    bonus = exploration * sqrt(log(child.parent.visits) / child.visits)
    return average_reward + bonus


def backpropagate(node, outcome):
    while node.parent is not None:
        node.visits += 1

        if outcome == "Tie":
            node.reward += 0.5
        elif outcome == node.parent.next_player:
            node.reward += 1.0

        node = node.parent

    node.visits += 1


def choose_move(position, player_to_move, iterations=500, exploration=sqrt(2)):
    if iterations < 1:
        raise ValueError("iterations must be at least 1")

    root = Node(position, player_to_move)
    if not root.available_moves:
        return None

    for _ in range(iterations):
        node = root

        while not node.available_moves and node.children:
            node = max(node.children, key=lambda child: uct_score(child, exploration))

        if node.available_moves:
            node = node.expand()

        outcome = rollout(node.position, node.next_player)
        backpropagate(node, outcome)

    return max(root.children, key=lambda child: child.visits).move