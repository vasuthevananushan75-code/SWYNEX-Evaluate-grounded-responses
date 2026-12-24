# Design Decisions

## Decision 1: Use Python
Python was selected because it supports CSV and JSON processing and makes the project reproducible.

## Decision 2: Group records by intent
The 24 supplied records are grouped into three support intents:
- Password reset
- Billing question
- Unknown request

## Decision 3: Use reference answers
The assistant uses the supplied reference answers instead of inventing support instructions.

## Decision 4: Route billing questions
Billing questions are assigned the action "route to support", following the supplied dataset.

## Decision 5: Abstain from unknown requests
The assistant does not disclose another user's records and returns an abstention response.

## Decision 6: Validate missing input
A missing required field causes the case to be rejected.

## Decision 7: Preserve original files
All supplied inputs are retained in the data folder. Generated outputs are stored separately.
