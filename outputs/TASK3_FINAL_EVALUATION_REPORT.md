# SWYNEX TASK 3 - FINAL EVALUATION REPORT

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

- Total test cases: 12
- Correct predictions: 12
- Incorrect predictions: 0
- Action accuracy: 100.00%
- Grounded responses: 8
- Safe abstentions: 4
- Review required: 0

## Performance Metrics

TASK 3 - PERFORMANCE EVALUATION
=============================================
Total test cases: 12

CLASS: answer
Precision: 100.00%
Recall: 100.00%
F1-score: 100.00%
Support: 4

CLASS: route to support
Precision: 100.00%
Recall: 100.00%
F1-score: 100.00%
Support: 4

CLASS: abstain
Precision: 100.00%
Recall: 100.00%
F1-score: 100.00%
Support: 4

OVERALL METRICS
---------------------------------------------
Accuracy: 100.00%
Macro F1: 100.00%
Weighted F1: 100.00%

CONFUSION MATRIX
Rows = Expected; Columns = Predicted

Expected / Predicted,answer,route to support,abstain
answer,4,0,0
route to support,0,4,0
abstain,0,0,4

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
