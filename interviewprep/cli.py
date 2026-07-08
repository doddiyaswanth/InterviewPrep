import argparse
from .analyzer import analyze_file
from .report import print_report


def main():

    parser = argparse.ArgumentParser(
        description="InterviewPrep"
    )

    parser.add_argument(
        "filename",
        help="Python file to analyze"
    )

    args = parser.parse_args()

    analysis = analyze_file(args.filename)

    print_report(analysis)