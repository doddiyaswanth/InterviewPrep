import os
import json


def print_report(analysis):

    print("=" * 40)
    print("InterviewPrep Report")
    print("=" * 40)

    print(f"\nFor Loops : {analysis['for_loops']}")
    print(f"While Loops : {analysis['while_loops']}")

    # ----------------------------
    # Topics
    # ----------------------------

    print("\nDetected Topics")

    if analysis["topics"]:

        for topic in analysis["topics"]:

            print(f"✔ {topic}")

            # JSON filename
            json_file = os.path.join(
                os.path.dirname(__file__),
                "knowledge",
                topic.lower() + ".json"
            )

            # Skip if JSON doesn't exist
            if not os.path.exists(json_file):
                continue

            with open(json_file, "r") as file:
                data = json.load(file)

            print("\nEstimated Time Complexity")
            print(data["time_complexity"])

            print("\nEstimated Space Complexity")
            print(data["space_complexity"])

            print("\nRelated Problems")

            for problem in data["related_problems"]:
                print("•", problem)

            print("\nInterview Questions")

            for i, question in enumerate(data["interview_questions"], 1):
                print(f"{i}. {question}")

            print("-" * 40)

    else:
        print("No topics detected")

    # ----------------------------
    # Patterns
    # ----------------------------

    print("\nDetected Patterns")

    if analysis["patterns"]:

        for pattern in analysis["patterns"]:
            print(f"✔ {pattern}")

    else:
        print("No patterns detected")

    # ----------------------------
    # Estimated Complexity
    # ----------------------------

    if "estimated_time" in analysis:

        print("\nEstimated Overall Time Complexity")
        print(analysis["estimated_time"])

    print("=" * 40)