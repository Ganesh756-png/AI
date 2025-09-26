def alpha_beta(node, depth, alpha, beta, maximizing_player, evaluate, get_children):
    if depth == 0 or not get_children(node):
        return evaluate(node)

    if maximizing_player:
        max_eval = float('-inf')
        for child in get_children(node):
            eval = alpha_beta(child, depth - 1, alpha, beta, False, evaluate, get_children)
            max_eval = max(max_eval, eval)
            alpha = max(alpha, eval)
            if beta <= alpha:
                break  # Beta cut-off
        return max_eval
    else:
        min_eval = float('inf')
        for child in get_children(node):
            eval = alpha_beta(child, depth - 1, alpha, beta, True, evaluate, get_children)
            min_eval = min(min_eval, eval)
            beta = min(beta, eval)
            if beta <= alpha:
                break  # Alpha cut-off
        return min_eval

# Sample game tree
tree = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': [], 'E': [], 'F': [], 'G': []
}

# Leaf node values
values = {
    'D': 3,
    'E': 5,
    'F': 6,
    'G': 9
}

# Evaluation function
def evaluate(node):
    return values.get(node, 0)

# Child retrieval function
def get_children(node):
    return tree.get(node, [])

# Run the algorithm
result = alpha_beta('A', 3, float('-inf'), float('inf'), True, evaluate, get_children)
print("Best value:", result)
