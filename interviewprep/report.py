import json
import os


def print_report(analysis):

    print("=" * 40)
    print("InterviewPrep Report")
    print("=" * 40)

    print(f"\nFor Loops : {analysis['for_loops']}")
    print(f"While Loops : {analysis['while_loops']}")

    print("\nDetected Topics")

    if analysis["topics"]:

        for topic in analysis["topics"]:

            print(f"✔ {topic}")

            json_file = os.path.join(
                os.path.dirname(__file__),
            "knowledge",
                topic.lower() + ".json"
            )

            with open(json_file, "r") as file:
                data = json.load(file)

            print("\nEstimated Time Complexity")
            print(analysis["estimated_time"])

            print("\nEstimated Space Complexity")
            print(data["space_complexity"])

            print("\nRelated Problems")
            for problem in data["related_problems"]:
                print("•", problem)

            print("\nInterview Questions")
            for i, q in enumerate(data["interview_questions"], 1):
                print(f"{i}. {q}")

    else:
        print("No topics detected")

    print("\nDetected Patterns")

    if analysis["patterns"]:
        for pattern in analysis["patterns"]:
            print(f"✔ {pattern}")
    else:
        print("No patterns detected")