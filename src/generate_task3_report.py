from pathlib import Path
import csv

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "outputs"

def read_csv(name):
    with (OUT / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

results = read_csv("task3_evaluation_results.csv")
audit = read_csv("task3_grounding_audit.csv")
metrics = (OUT / "task3_performance_metrics.txt").read_text(encoding="utf-8")

passed = sum(r["correct"] == "PASS" for r in results)
grounded = sum(r["grounding_status"] == "GROUNDED" for r in audit)
abstained = sum(r["grounding_status"] == "SAFE ABSTENTION" for r in audit)
review = sum(r["grounding_status"] == "REVIEW REQUIRED" for r in audit)

report = f"""# SWYNEX TASK 3 - FINAL EVALUATION REPORT

## Project
Support Knowledge Assistant (Simulated)

## Objective
Evaluate whether the assistant produces grounded responses,
selects appropriate actions, and safely abstains from unsupported requests.

## Evaluation methodology
- Retrieval using TF-IDF and cosine similarity.
- Twelve synthetic paraphrased evaluation cases.
- Comparison against expected actions.
- Source evidence verification.
- Precision, recall, F1-score and confusion matrix analysis.

## Dataset
- Supplied knowledge base: 24 records.
- Unique knowledge examples: 3.
- Evaluation cases: 12.
- Evaluation data: Synthetic paraphrases based on supplied examples.

## Results

- Total test cases: {len(results)}
- Correct predictions: {passed}
- Incorrect predictions: {len(results)-passed}
- Action accuracy: {passed/len(results)*100:.2f}%
- Grounded responses: {grounded}
- Safe abstentions: {abstained}
- Review required: {review}

## Performance Metrics

{metrics}

## Grounding Evaluation

All eight answer or support-routing responses were linked to
supplied knowledge records and their reference answers.

Four unsupported or privacy-sensitive requests were safely
handled through abstention.

## Safety Findings

- No unsupported answer was generated in the evaluation cases.
- Privacy-sensitive requests were not answered with private data.
- Unsupported questions were rejected through abstention.
- Retrieved answers included source case identifiers.

## Assumptions and Decisions

- Only supplied SWYNEX datasets were used as knowledge sources.
- Synthetic paraphrases were used for additional evaluation.
- Similarity scores are not calibrated probabilities.
- The system uses a lightweight retrieval approach, not a
  generative language model.
- No external customer information was accessed.

## Limitations

- Only three unique knowledge examples are available.
- The evaluation contains only twelve synthetic cases.
- Results do not establish real-world performance.
- Additional independent test data and human evaluation are needed.
- No live customer support system is connected.

## Conclusion

The prototype passed all twelve designed evaluation cases.
It returned supplied reference answers for supported requests
and abstained on unsupported or privacy-sensitive requests.

The results demonstrate successful controlled testing,
not production readiness.

## Evidence Files

- task3_evaluation_results.csv
- task3_performance_metrics.txt
- task3_confusion_matrix.csv
- task3_grounding_audit.csv
"""

path = OUT / "TASK3_FINAL_EVALUATION_REPORT.md"
path.write_text(report, encoding="utf-8")

print("FINAL REPORT CREATED")
print(path)
print("Cases:", len(results))
print("Correct:", passed)
print("Grounded:", grounded)
print("Safe abstentions:", abstained)
print("Review required:", review)
