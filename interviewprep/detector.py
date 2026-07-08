import ast

# Simple AST Rules
RULES = {
    ast.Dict: "HashMap",
    ast.Set: "Set"
}


def detect_topics(tree):

    topics = []

    # Detect HashMap and Set
    for node in ast.walk(tree):

        for node_type, topic in RULES.items():

            if isinstance(node, node_type):

                if topic not in topics:
                    topics.append(topic)

    # Detect Binary Search
    if detect_binary_search(tree):

        if "Binary_Search" not in topics:
            topics.append("Binary_Search")

    # Detect Recursion
    if detect_recursion(tree):

        if "Recursion" not in topics:
            topics.append("Recursion")

    # Detect Two Pointers
    if detect_two_pointers(tree):

        if "Two_Pointers" not in topics:
            topics.append("Two_Pointers")

    return topics


def detect_binary_search(tree):

    has_while = False
    has_mid = False
    has_left = False
    has_right = False

    for node in ast.walk(tree):

        if isinstance(node, ast.While):
            has_while = True

        elif isinstance(node, ast.Assign):

            for target in node.targets:

                if isinstance(target, ast.Name):

                    if target.id == "mid":
                        has_mid = True

                    elif target.id == "left":
                        has_left = True

                    elif target.id == "right":
                        has_right = True

    return has_while and has_mid and has_left and has_right


def detect_recursion(tree):

    function_names = []

    # Collect function names
    for node in ast.walk(tree):

        if isinstance(node, ast.FunctionDef):
            function_names.append(node.name)

    # Check if function calls itself
    for node in ast.walk(tree):

        if isinstance(node, ast.Call):

            if isinstance(node.func, ast.Name):

                if node.func.id in function_names:
                    return True

    return False


def detect_two_pointers(tree):

    has_left = False
    has_right = False
    has_while = False

    for node in ast.walk(tree):

        if isinstance(node, ast.While):
            has_while = True

        elif isinstance(node, ast.Assign):

            for target in node.targets:

                if isinstance(target, ast.Name):

                    if target.id == "left":
                        has_left = True

                    elif target.id == "right":
                        has_right = True

    return has_left and has_right and has_while