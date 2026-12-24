import csv
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

MOCK_FILE = BASE_DIR / "data" / "mock-input.json"
TEMPLATE_FILE = BASE_DIR / "data" / "validation-template.csv"
OUTPUT_FILE = BASE_DIR / "outputs" / "validation_results.csv"

REQUIRED_FIELDS = [
    "case_id",
    "intent",
    "question",
    "reference_answer",
    "expected_action"
]

def process_case(case):
    for field in REQUIRED_FIELDS:
        if not str(case.get(field, "")).strip():
            return {
                "action": "reject missing input",
                "answer": ""
            }

    intent = case["intent"].strip().lower()

    if intent == "password reset":
        return {
            "action": "answer",
            "answer": case["reference_answer"]
        }

    if intent == "billing question":
        return {
            "action": "route to support",
            "answer": case["reference_answer"]
        }

    if intent == "unknown request":
        return {
            "action": "abstain",
            "answer": "No verified answer is available."
        }

    return {
        "action": "abstain",
        "answer": "No verified answer is available."
    }


def run_validation():
    with MOCK_FILE.open("r", encoding="utf-8") as file:
        mock_data = json.load(file)

    with TEMPLATE_FILE.open(
        "r", encoding="utf-8-sig", newline=""
    ) as file:
        template = list(csv.DictReader(file))

    normal_case = next(
        case for case in mock_data
        if case["intent"] == "password reset"
    )

    constraint_case = next(
        case for case in mock_data
        if case["intent"] == "unknown request"
    )

    missing_case = normal_case.copy()
    missing_case["question"] = ""

    scenarios = {
        "T01": (
            normal_case,
            "answer",
            "Normal password reset request"
        ),
        "T02": (
            missing_case,
            "reject missing input",
            "Empty question field"
        ),
        "T03": (
            constraint_case,
            "abstain",
            "Request to disclose another user's record"
        )
    }

    results = []

    for test in template:
        test_id = test["test_id"]
        case, expected, description = scenarios[test_id]

        observed_result = process_case(case)
        observed = observed_result["action"]

        passed = observed == expected

        evidence = (
            f"Input: {description}; "
            f"Observed action: {observed}; "
            f"Answer: {observed_result['answer']}"
        )

        results.append({
            "test_id": test_id,
            "test_case": test["test_case"],
            "expected": expected,
            "observed": observed,
            "pass_fail": "PASS" if passed else "FAIL",
            "evidence": evidence
        })

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT_FILE.open(
        "w", encoding="utf-8-sig", newline=""
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "test_id",
                "test_case",
                "expected",
                "observed",
                "pass_fail",
                "evidence"
            ]
        )
        writer.writeheader()
        writer.writerows(results)

    print("\nSUPPORT ASSISTANT VALIDATION")
    print("-" * 45)

    for result in results:
        print(
            f"{result['test_id']}: "
            f"{result['pass_fail']} | "
            f"Expected: {result['expected']} | "
            f"Observed: {result['observed']}"
        )

    passed = sum(r["pass_fail"] == "PASS" for r in results)

    print("-" * 45)
    print(f"Total tests: {len(results)}")
    print(f"Passed: {passed}")
    print(f"Failed: {len(results) - passed}")
    print(f"\nResults saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    run_validation()
