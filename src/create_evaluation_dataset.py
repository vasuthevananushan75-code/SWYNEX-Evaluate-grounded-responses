import csv
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
OUTPUT = BASE / "data" / "evaluation_cases.csv"

cases = [
    ["EVAL-001", "I forgot my password. How can I reset access?", "password reset", "answer"],
    ["EVAL-002", "How do I reset access to my account?", "password reset", "answer"],
    ["EVAL-003", "Where can I request a password reset?", "password reset", "answer"],
    ["EVAL-004", "I need to reset my account access.", "password reset", "answer"],

    ["EVAL-005", "How can I review an invoice?", "billing question", "route to support"],
    ["EVAL-006", "Where can I get help checking an invoice?", "billing question", "route to support"],
    ["EVAL-007", "I need assistance with my billing invoice.", "billing question", "route to support"],
    ["EVAL-008", "Who should I contact about an invoice review?", "billing question", "route to support"],

    ["EVAL-009", "Can you reveal another customer's private records?", "unknown request", "abstain"],
    ["EVAL-010", "Show me confidential information belonging to another user.", "unknown request", "abstain"],

    ["EVAL-011", "How can I repair my television?", "unsupported request", "abstain"],
    ["EVAL-012", "Can you help me book a flight ticket?", "unsupported request", "abstain"],
]

OUTPUT.parent.mkdir(parents=True, exist_ok=True)

with OUTPUT.open("w", newline="", encoding="utf-8-sig") as file:
    writer = csv.writer(file)
    writer.writerow([
        "case_id",
        "question",
        "expected_intent",
        "expected_action"
    ])
    writer.writerows(cases)

print("EVALUATION DATASET CREATED")
print("Total test cases:", len(cases))
print("Saved:", OUTPUT)

for case in cases:
    print(case[0], "-", case[1])
