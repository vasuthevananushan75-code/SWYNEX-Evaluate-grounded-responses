# Task 2 - Technical Decisions

## 1. Retrieval approach
A lightweight TF-IDF retrieval engine with cosine similarity was selected.

Reason:
- No external API is required.
- It works with the supplied CSV knowledge base.
- It is reproducible and easy to inspect.

## 2. Knowledge source
The assistant reads data/practice-data.csv.

Only verified supplied reference answers are returned.

## 3. Text preprocessing
- Convert text to lowercase.
- Extract word tokens.
- Remove common stop words.
- Apply basic word normalization.

## 4. Safety
- Unknown questions abstain.
- Privacy-sensitive questions do not disclose records.
- Empty inputs are rejected.
- Unsupported answers are not fabricated.

## 5. Evidence
Every retrieved answer includes its source case ID.

## 6. Validation
- Four manual functional scenarios passed.
- Five new automated tests passed.
- Five existing Task 1 tests passed.
- Total automated tests: 10/10.

## 7. Limitations
The similarity score is not a calibrated confidence probability.
The system is a retrieval prototype, not a production support assistant.
