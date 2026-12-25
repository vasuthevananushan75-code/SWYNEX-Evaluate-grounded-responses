# SWYNEX Technologies – Artificial Intelligence Internship

## Task 1: Define Support Intents and Test Cases
Status: Approved

Defined support intents, assumptions and functional test cases.

## Task 2: Integrate Model with Knowledge Base
Status: Approved

Implemented a TF-IDF retrieval-based Support Knowledge Assistant using the supplied CSV knowledge base.

Features:
- Password reset responses
- Billing support routing
- Privacy protection
- Unsupported question abstention
- Source evidence tracking

## Task 3: Evaluate Grounded Responses
Status: Completed - Ready for Review

### Evaluation Methodology
- 12 synthetic paraphrased test cases
- TF-IDF retrieval evaluation
- Grounded response verification
- Safety and abstention testing
- Precision, Recall and F1-score
- Confusion Matrix

### Evaluation Results

| Metric | Result |
|---|---:|
| Test cases | 12 |
| Correct predictions | 12 |
| Action accuracy | 100% |
| Grounded responses | 8 |
| Safe abstentions | 4 |
| Review required | 0 |
| Macro F1-score | 100% |
| Weighted F1-score | 100% |

Note: Results apply only to the 12 designed synthetic test cases.

### Project Structure

- data/ - Supplied and evaluation datasets
- src/ - Python implementation and evaluation scripts
- tests/ - Automated tests
- documentation/ - Assumptions and technical decisions
- outputs/ - Evaluation results and reports
- validation/ - Validation templates

### Important Scripts

Run the assistant:
    python src/knowledge_assistant.py

Evaluate responses:
    python src/task3_evaluate.py

Calculate performance metrics:
    python src/task3_metrics.py

Run grounding audit:
    python src/task3_grounding_audit.py

Generate final report:
    python src/generate_task3_report.py

### Evidence Files

- outputs/task3_evaluation_results.csv
- outputs/task3_performance_metrics.txt
- outputs/task3_confusion_matrix.csv
- outputs/task3_grounding_audit.csv
- outputs/TASK3_FINAL_EVALUATION_REPORT.md

### Documentation

- documentation/assumptions_task3.md
- documentation/decisions_task3.md

### Limitations

- Only three unique knowledge examples are available.
- Evaluation uses synthetic paraphrased questions.
- Similarity scores are not calibrated probabilities.
- Additional independent testing and human evaluation are required.
- The prototype is not production-ready.

## Technologies

- Python 3.13
- TF-IDF
- Cosine Similarity
- CSV
- Python unittest

## Internship

SWYNEX Technologies
Artificial Intelligence Internship
