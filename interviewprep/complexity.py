import ast

def estimate_time_complexity(tree):

    loop_depth = 0
    max_depth = 0

    def visit(node, depth):

        nonlocal max_depth

        if isinstance(node, (ast.For, ast.While)):
            depth += 1
            max_depth = max(max_depth, depth)

        for child in ast.iter_child_nodes(node):
            visit(child, depth)

    visit(tree, 0)

    if max_depth == 0:
        return "O(1)"

    elif max_depth == 1:
        return "O(n)"

    elif max_depth == 2:
        return "O(n²)"

    else:
        return f"O(n^{max_depth})"