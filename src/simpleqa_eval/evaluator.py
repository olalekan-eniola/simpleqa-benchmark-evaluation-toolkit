import csv
import json
from pathlib import Path

VALID_LABELS = {"correct", "incorrect", "not attempted"}
REQUIRED_COLUMNS = {
    "question_id", "question", "reference_answer", "model_answer", "label", "reviewer_notes",
}


def load_evaluations(csv_path):
    """Load and validate reviewer-labelled evaluation rows from a CSV file."""
    path = Path(csv_path)
    if not path.is_file():
        raise FileNotFoundError(f"Evaluation file not found: {path}")
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        missing = REQUIRED_COLUMNS - set(reader.fieldnames or [])
        if missing:
            raise ValueError("Missing required CSV columns: " + ", ".join(sorted(missing)))
        rows = []
        for line_number, raw in enumerate(reader, start=2):
            row = {key: (value or "").strip() for key, value in raw.items()}
            label = row["label"].lower()
            if label not in VALID_LABELS:
                raise ValueError(f"Invalid label on CSV line {line_number}: {row['label']!r}. Use Correct, Incorrect or Not Attempted.")
            row["label"] = label
            if not row["question_id"] or not row["question"]:
                raise ValueError(f"Question ID and question are required on CSV line {line_number}.")
            rows.append(row)
    if not rows:
        raise ValueError("The CSV contains no evaluation rows.")
    return rows


def calculate_metrics(rows):
    """Calculate transparent summary metrics from human-entered labels."""
    counts = {label: 0 for label in VALID_LABELS}
    for row in rows:
        label = row["label"].strip().lower()
        if label not in VALID_LABELS:
            raise ValueError(f"Unsupported label: {row['label']!r}")
        counts[label] += 1
    total = len(rows)
    attempted = counts["correct"] + counts["incorrect"]
    correct = counts["correct"]
    return {
        "total_questions": total,
        "correct": correct,
        "incorrect": counts["incorrect"],
        "not_attempted": counts["not attempted"],
        "overall_accuracy_percent": round((correct / total) * 100, 2) if total else 0.0,
        "attempted_accuracy_percent": round((correct / attempted) * 100, 2) if attempted else 0.0,
        "not_attempted_rate_percent": round((counts["not attempted"] / total) * 100, 2) if total else 0.0,
    }


def write_json_report(metrics, output_path):
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(metrics, indent=2) + "\n", encoding="utf-8")
    return path
