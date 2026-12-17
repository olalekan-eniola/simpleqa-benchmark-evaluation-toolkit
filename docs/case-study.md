# Case Study: Human-Led Factual QA Evaluation

**Project:** SimpleQA Benchmark Evaluation Toolkit  
**Project type:** Independent portfolio implementation  
**Focus:** Factual accuracy, reference-answer comparison, evaluation labels and reporting

## 1. Problem

Factual question-answering evaluations need a consistent way to compare a model's response with an established reference answer, record the review decision and summarise results. Without a structured record, it is harder to explain why an answer was marked correct, incorrect or unanswered, and harder to review recurring error patterns.

## 2. Relevant evaluation experience

In my SimpleQA evaluation work, I reviewed AI-generated responses against existing SimpleQA benchmark questions and verified reference answers. The task involved assessing whether the model's response matched the expected answer and recording an evaluation outcome.

This repository is a separate, independent portfolio implementation that demonstrates a simple way to organise human-entered evaluation labels and calculate summary metrics. It does not reproduce an internal evaluation platform, contain official SimpleQA data, or claim that I authored the benchmark questions or reference answers.

## 3. Methodology

The demonstration uses a human-in-the-loop process:

1. **Establish the reference:** Start with a factual question and a trusted reference answer.
2. **Capture the response:** Record the model answer without changing its meaning.
3. **Compare:** Check whether the response answers the question and agrees with the reference. Consult reliable source material when needed.
4. **Assign a label:** Choose one of the supported outcomes:
   - `Correct`: the answer is factually consistent with the reference.
   - `Incorrect`: the answer conflicts with the reference or gives an incorrect response.
   - `Not Attempted`: the model does not provide an answer.
5. **Explain the decision:** Add a concise reviewer note that identifies the reason for the label.
6. **Summarise:** Run the toolkit to validate the CSV and calculate evaluation metrics.
7. **Review errors:** Inspect incorrect and unanswered items for possible patterns.

The code validates the structure and labels, then calculates metrics. The factual judgement remains the reviewer's responsibility; the toolkit does not automatically verify or grade answers.

## 4. Demonstration results

The repository includes **eight synthetic demonstration records**. The following values are calculated from that sample file; they are not results from an official SimpleQA benchmark run or a claim about a production model.

| Measure | Sample result |
|---|---:|
| Questions in sample | 8 |
| Correct | 5 |
| Incorrect | 2 |
| Not Attempted | 1 |
| Overall accuracy | 62.50% |
| Accuracy on attempted answers | 71.43% |
| Not-attempted rate | 12.50% |

![Synthetic demonstration results for the sample CSV](images/simpleqa-results.svg)

### How to interpret the metrics

- **Overall accuracy** uses all eight questions as the denominator, including the unanswered item.
- **Attempted-answer accuracy** excludes the Not Attempted item and measures correct answers among attempted responses.
- **Not-attempted rate** makes unanswered responses visible instead of hiding them inside a single accuracy number.

### Example error-review observations

The sample records include two incorrect responses and one unanswered response:

- A response gives `Ag` for the chemical symbol of gold, while the reference is `Au`.
- A response gives `1` as the smallest prime number, while the reference is `2`.
- One question about the largest ocean is marked Not Attempted because the demonstration model-answer field is empty.

These are deliberately simple examples used to show how reviewer notes and labels are represented. They are not actual model outputs from a live benchmark run.

## 5. Implementation

- **Input:** CSV records containing question ID, question, reference answer, model answer, label and reviewer notes.
- **Validation:** Required-column checks, non-empty question identifiers and supported-label checks.
- **Metrics:** Overall accuracy, attempted-answer accuracy and not-attempted rate.
- **Output:** A JSON report written to a user-selected path.
- **Quality checks:** Unit tests for metric calculations, sample-file loading and rejection of an invalid label.
- **Automation:** A GitHub Actions workflow runs the unit tests on pushes and pull requests.

## 6. Reproduce the demonstration

From the repository root:

```bash
python -m src.simpleqa_eval.cli data/sample_evaluations.csv --report reports/sample_summary.json
```

Run the tests:

```bash
python -m unittest discover -s tests -v
```

## 7. Limitations

- The sample records are synthetic and must not be presented as official SimpleQA benchmark data.
- The toolkit does not retrieve sources, browse the web or independently establish reference answers.
- Labels are supplied by a human reviewer; the script only validates and summarises them.
- The sample is small and is intended to demonstrate the workflow, not to support statistical conclusions about model quality.

## 8. Potential next improvements

- Add reviewer confidence and source-reference fields.
- Support multiple reviewers and disagreement tracking.
- Add category-level breakdowns and error analysis.
- Export a more detailed report showing each incorrect and unanswered item.

## Portfolio transparency

This is an independent portfolio project demonstrating a structured evaluation workflow. The synthetic sample results are illustrative only. They should be kept separate from any real benchmark evaluation results or confidential task data.
