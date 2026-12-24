# Assumptions

## Project scope
This is a simulated Support Knowledge Assistant project. All supplied records are treated as synthetic practice data.

## Input assumptions
- The practice dataset contains 24 records.
- Each record has five required fields:
  case_id, intent, question, reference_answer, expected_action.
- The supplied CSV and JSON files are the only data sources.
- Original input files are preserved without modification.

## Intent assumptions
1. Password reset: The assistant provides the supplied reference answer.
2. Billing question: The assistant routes the user to billing support.
3. Unknown request: The assistant abstains when no verified answer is available.

## Validation assumptions
- Empty required fields must be rejected.
- Requests for another user's records must not receive an answer.
- Only documented intents are handled.
- Unknown intents result in abstention.

## Limitations
- This is a rule-based simulation, not a trained AI model.
- It does not connect to real customer accounts or databases.
- It does not perform actual password resets or invoice reviews.
- The three validation scenarios are basic functional checks, not complete production testing.
