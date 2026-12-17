import argparse
import json

from .evaluator import calculate_metrics, load_evaluations, write_json_report


def main():
    parser = argparse.ArgumentParser(
        description="Summarise human labels from a factual QA benchmark evaluation CSV."
    )
    parser.add_argument("csv_file", help="Path to the labelled evaluation CSV.")
    parser.add_argument("--report", help="Optional path for a JSON metrics report.")
    args = parser.parse_args()

    rows = load_evaluations(args.csv_file)
    metrics = calculate_metrics(rows)
    print(json.dumps(metrics, indent=2))

    if args.report:
        report_path = write_json_report(metrics, args.report)
        print(f"\nReport saved to: {report_path}")


if __name__ == "__main__":
    main()
