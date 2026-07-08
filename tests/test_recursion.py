from interviewprep.detector import detect_topics
import ast


def test_recursion():

    code = '''
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n-1)
'''

    tree = ast.parse(code)

    topics = detect_topics(tree)

    assert "Recursion" in topics