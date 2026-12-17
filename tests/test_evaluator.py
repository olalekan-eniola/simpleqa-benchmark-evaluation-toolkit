import csv
import tempfile
import unittest
from pathlib import Path

from src.simpleqa_eval.evaluator import calculate_metrics, load_evaluations


class EvaluatorTests(unittest.TestCase):
    def test_metrics(self):
        rows = [{"label": "correct"}, {"label": "incorrect"}, {"label": "not attempted"}, {"label": "correct"}]
        result = calculate_metrics(rows)
        self.assertEqual(result["total_questions"], 4)
        self.assertEqual(result["correct"], 2)
        self.assertEqual(result["incorrect"], 1)
        self.assertEqual(result["not_attempted"], 1)
        self.assertEqual(result["overall_accuracy_percent"], 50.0)
        self.assertEqual(result["attempted_accuracy_percent"], 66.67)
        self.assertEqual(result["not_attempted_rate_percent"], 25.0)

    def test_load_sample_csv(self):
        path = Path(__file__).parents[1] / "data" / "sample_evaluations.csv"
        rows = load_evaluations(path)
        self.assertEqual(len(rows), 8)
        self.assertEqual(rows[0]["label"], "correct")

    def test_invalid_label_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "bad.csv"
            with path.open("w", newline="", encoding="utf-8") as handle:
                writer = csv.DictWriter(handle, fieldnames=["question_id", "question", "reference_answer", "model_answer", "label", "reviewer_notes"])
                writer.writeheader()
                writer.writerow({"question_id": "X1", "question": "Question?", "reference_answer": "A", "model_answer": "B", "label": "Maybe", "reviewer_notes": ""})
            with self.assertRaises(ValueError):
                load_evaluations(path)


if __name__ == "__main__":
    unittest.main()
