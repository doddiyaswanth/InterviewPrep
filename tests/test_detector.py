from interviewprep.detector import detect_topics
import ast


def test_hashmap():

    code = """
nums = {}
"""

    tree = ast.parse(code)

    topics = detect_topics(tree)

    assert "HashMap" in topics