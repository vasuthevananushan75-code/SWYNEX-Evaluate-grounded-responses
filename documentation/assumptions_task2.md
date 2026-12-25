# Task 2 - Assumptions

## Project
Support Knowledge Assistant

## Data
- Only supplied SWYNEX practice data and mock inputs are used.
- The dataset contains fictional support examples.
- No real customer records or external private information are used.
- Repeated examples are consolidated into one representative record per intent.

## Functional assumptions
- Password reset questions can use the supplied reference answer.
- Billing questions must be routed to support.
- Unknown or privacy-sensitive requests must abstain.
- Unsupported questions must not receive invented answers.
- Empty questions must be rejected.

## Technical assumptions
- English-language text is used.
- TF-IDF and cosine similarity are sufficient for this small demonstration.
- Retrieval confidence is treated as a similarity score, not a probability.

## Limitations
- Only three unique knowledge records are available.
- The assistant does not connect to a live support system.
- The assistant does not perform actual password resets or billing operations.
- Broader language understanding requires additional licensed data and evaluation.
