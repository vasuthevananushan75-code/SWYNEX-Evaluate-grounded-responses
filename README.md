# SWYNEX Technologies – Artificial Intelligence Internship

## Task 1: Define Support Intents and Test Cases
Completed and approved.

## Task 2: Integrate Model with Knowledge Base

### Project
Support Knowledge Assistant (Simulated)

### Objective
Integrate a lightweight retrieval model with the supplied support knowledge base to provide grounded responses.

### Technologies
- Python 3.13
- TF-IDF
- Cosine Similarity
- CSV Knowledge Base
- Python unittest

### Architecture

User Question
    |
Text Preprocessing
    |
TF-IDF Vectorization
    |
Cosine Similarity Retrieval
    |
Confidence Threshold and Evidence Check
    |
Action Decision
    |
Answer / Route to Support / Abstain

### Supported Intents

| Intent | Action |
|---|---|
| Password reset | Answer |
| Billing question | Route to support |
| Unknown request | Abstain |

### Validation Results

- Manual tests: 4/4 passed
- Automated tests: 10/10 passed
- Password reset retrieval: Passed
- Billing retrieval: Passed
- Privacy protection: Passed
- Unsupported question handling: Passed
- Empty input handling: Passed

### Evidence
- outputs/task2_validation_results.csv
- outputs/task2_validation_evidence.txt

### Documentation
- documentation/assumptions_task2.md
- documentation/decisions_task2.md

### Main Implementation
- src/knowledge_assistant.py
- src/generate_task2_evidence.py
- tests/test_knowledge_assistant.py

### Limitations
- Uses three unique supplied knowledge records.
- Similarity scores are not calibrated probabilities.
- No live customer support system is connected.
- Responses are restricted to supplied reference answers.

### Reproduce the project

Run automated tests:

    python -m unittest discover -s tests -v

Run the assistant:

    python src/knowledge_assistant.py

Generate evidence:

    python src/generate_task2_evidence.py

## Internship
SWYNEX Technologies
Artificial Intelligence Internship
