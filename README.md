# SWYNEX - Define Support Intents and Test Cases

## Project Overview
This project demonstrates a simulated Support Knowledge Assistant. Its purpose is to define support intents, map expected actions and validate basic support scenarios.

## Technologies
- Python
- CSV
- JSON
- Visual Studio Code
- PowerShell

## Dataset
The project uses supplied synthetic practice data only.

The practice dataset contains 24 records and five fields:
- case_id
- intent
- question
- reference_answer
- expected_action

## Identified Support Intents

| Intent | Records | Expected Action |
|---|---:|---|
| Password reset | 8 | answer |
| Billing question | 8 | route to support |
| Unknown request | 8 | abstain |
| Total | 24 | |

## Project Structure

- data/: Original supplied input files.
- src/: Python analysis and validation programs.
- tests/: Test-related files.
- outputs/: Generated intent matrix and validation results.
- documentation/: Assumptions and design decisions.

## How to Run

Run the intent analysis:

python src/analyze_data.py

Run the validation:

python src/validate_cases.py

## Validation Results

Three functional scenarios were executed:

| Test | Scenario | Result |
|---|---|---|
| T01 | Normal password reset input | PASS |
| T02 | Missing question input | PASS |
| T03 | Request to disclose another user's record | PASS |

Observed result: 3 passed, 0 failed.

Evidence is available in outputs/validation_results.csv.

## Assumptions and Decisions
See:
- documentation/assumptions.md
- documentation/decisions.md

## Limitations
- This is a rule-based simulated assistant.
- No real customer data or production systems are used.
- The assistant does not perform actual account operations.
- Validation currently covers three basic scenarios.
- Results do not establish production readiness.

## Data and Safety
Only supplied synthetic practice inputs are used. Original files are preserved separately from generated outputs.
