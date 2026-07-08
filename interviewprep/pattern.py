import ast


def detect_patterns(tree):

    patterns = []

    max_depth = 0

    def visit(node, depth):

        nonlocal max_depth

        if isinstance(node, (ast.For, ast.While)):
            depth += 1
            max_depth = max(max_depth, depth)

        for child in ast.iter_child_nodes(node):
            visit(child, depth)

    visit(tree, 0)

    if max_depth == 1:
        patterns.append("Single Pass")

    elif max_depth == 2:
        patterns.append("Nested Loop")

    elif max_depth >= 3:
        patterns.append("Deep Nested Loop")

    return patterns