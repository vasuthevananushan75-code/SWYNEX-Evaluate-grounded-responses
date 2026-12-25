# Task 3 - Technical Decisions

## 1. Evaluation Method
Used a controlled evaluation dataset containing 12 synthetic questions.

## 2. Performance Metrics
Calculated:
- Accuracy
- Precision
- Recall
- Macro F1-score
- Weighted F1-score
- Confusion Matrix

## 3. Grounding Verification
Checked retrieved answers against supplied reference answers and source case IDs.

## 4. Safety Evaluation
Tested privacy-sensitive and unsupported requests to verify abstention.

## 5. Evaluation Results
- Action accuracy: 100%
- Grounded answer rate: 100%
- Abstention recall: 100%
- Grounded responses: 8
- Safe abstentions: 4
- Review required: 0

## 6. Technical Limitations
- TF-IDF is a lightweight retrieval method.
- Similarity scores are not calibrated probabilities.
- Evaluation results apply only to the designed synthetic test cases.
- The prototype is not production-ready.
