import ast
from .detector import detect_topics
from .complexity import estimate_time_complexity
from .pattern import detect_patterns

def analyze_file(filename):

    # Read Python file
    with open(filename, "r") as file:
        source = file.read()

    # Convert source code to AST
    tree = ast.parse(source)

    # Store analysis results
    analysis = {

    "for_loops":0,
    "while_loops":0,
    "dictionary":False,
    "topics":[],
    "patterns":[]
}

    # Analyze AST
    for node in ast.walk(tree):

        # Count for loops
        if isinstance(node, ast.For):
            analysis["for_loops"] += 1

        # Count while loops
        elif isinstance(node, ast.While):
            analysis["while_loops"] += 1

        # Detect dictionary
        elif isinstance(node, ast.Dict):
            analysis["dictionary"] = True

    # Detect topics using detector.py
    analysis["topics"] = detect_topics(tree)

    analysis["estimated_time"] = estimate_time_complexity(tree)

    analysis["patterns"] = detect_patterns(tree)

    return analysis

    return analysis