import ast

# ----------------------------
# Simple AST Rules
# ----------------------------

RULES = {
    ast.Dict: "HashMap",
    ast.Set: "Set"
}


# ----------------------------
# Binary Search Detection
# ----------------------------

def detect_binary_search(tree):

    has_mid = False
    has_while = False

    for node in ast.walk(tree):

        if isinstance(node, ast.While):
            has_while = True

        if isinstance(node, ast.Name):
            if node.id == "mid":
                has_mid = True

    return has_mid and has_while


# ----------------------------
# Recursion Detection
# ----------------------------

def detect_recursion(tree):

    for node in ast.walk(tree):

        if isinstance(node, ast.FunctionDef):

            function_name = node.name

            for child in ast.walk(node):

                if isinstance(child, ast.Call):

                    if isinstance(child.func, ast.Name):

                        if child.func.id == function_name:
                            return True

    return False


# ----------------------------
# Sliding Window Detection
# ----------------------------

def detect_sliding_window(tree):

    has_left = False
    has_right = False
    has_for = False

    for node in ast.walk(tree):

        if isinstance(node, ast.For):
            has_for = True

        if isinstance(node, ast.Name):

            if node.id == "left":
                has_left = True

            if node.id == "right":
                has_right = True

    return has_for and has_left and has_right


# ----------------------------
# Two Pointers Detection
# ----------------------------

def detect_two_pointers(tree):

    has_left = False
    has_right = False
    has_while = False

    for node in ast.walk(tree):

        if isinstance(node, ast.While):
            has_while = True

        if isinstance(node, ast.Name):

            if node.id == "left":
                has_left = True

            if node.id == "right":
                has_right = True

    return has_left and has_right and has_while


# ----------------------------
# Prefix Sum Detection
# ----------------------------

def detect_prefix_sum(tree):

    for node in ast.walk(tree):

        if isinstance(node, ast.Name):

            if node.id == "prefix":
                return True

    return False


# ----------------------------
# DFS Detection
# ----------------------------

def detect_dfs(tree):

    for node in ast.walk(tree):

        if isinstance(node, ast.FunctionDef):

            if node.name.lower() == "dfs":
                return True

    return False


# ----------------------------
# BFS Detection
# ----------------------------

def detect_bfs(tree):

    has_queue = False

    for node in ast.walk(tree):

        if isinstance(node, ast.Name):

            if node.id == "queue":
                has_queue = True

        if isinstance(node, ast.Attribute):

            if node.attr == "popleft":
                return True

    return has_queue


# ----------------------------
# Dynamic Programming Detection
# ----------------------------

def detect_dp(tree):

    for node in ast.walk(tree):

        if isinstance(node, ast.Name):

            if node.id == "dp":
                return True

            if node.id == "memo":
                return True

    return False


# ----------------------------
# Main Topic Detector
# ----------------------------

def detect_topics(tree):

    topics = []

    # Basic Rules
    for node in ast.walk(tree):

        for node_type, topic in RULES.items():

            if isinstance(node, node_type):

                if topic not in topics:
                    topics.append(topic)

    # Advanced Rules

    if detect_binary_search(tree):
        topics.append("Binary_Search")

    if detect_recursion(tree):
        topics.append("Recursion")

    if detect_sliding_window(tree):
        topics.append("Sliding_Window")

    if detect_two_pointers(tree):
        topics.append("Two_Pointers")

    if detect_prefix_sum(tree):
        topics.append("Prefix_Sum")

    if detect_dfs(tree):
        topics.append("DFS")

    if detect_bfs(tree):
        topics.append("BFS")

    if detect_dp(tree):
        topics.append("Dynamic_Programming")

    # Remove duplicates

    topics = list(dict.fromkeys(topics))

    return topics