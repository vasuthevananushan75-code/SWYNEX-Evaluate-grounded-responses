import csv
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE / "src"))

from knowledge_assistant import KnowledgeAssistant

INPUT = BASE / "data" / "evaluation_cases.csv"
OUTPUT = BASE / "outputs" / "task3_evaluation_results.csv"

assistant = KnowledgeAssistant()

with INPUT.open("r", encoding="utf-8-sig", newline="") as file:
    cases = list(csv.DictReader(file))

with (BASE / "data" / "practice-data.csv").open(
    "r", encoding="utf-8-sig", newline=""
) as file:
    knowledge = list(csv.DictReader(file))

knowledge_by_id = {row["case_id"]: row for row in knowledge}

results = []

for case in cases:
    prediction = assistant.answer(case["question"])

    expected = case["expected_action"]
    observed = prediction["action"]

    correct = expected == observed

    source_id = prediction.get("source")
    source_record = knowledge_by_id.get(source_id)

    grounded = (
        observed in ("answer", "route to support")
        and source_record is not None
        and prediction["answer"] == source_record["reference_answer"]
        and observed == source_record["expected_action"]
    )

    results.append({
        "case_id": case["case_id"],
        "question": case["question"],
        "expected_action": expected,
        "observed_action": observed,
        "correct": "PASS" if correct else "FAIL",
        "confidence": prediction.get("confidence", 0),
        "source_id": source_id or "NONE",
        "grounded": "PASS" if grounded else "NOT_APPLICABLE" if observed == "abstain" else "FAIL",
        "answer": prediction["answer"]
    })

OUTPUT.parent.mkdir(parents=True, exist_ok=True)

with OUTPUT.open("w", encoding="utf-8-sig", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=results[0].keys())
    writer.writeheader()
    writer.writerows(results)

total = len(results)
correct = sum(r["correct"] == "PASS" for r in results)
grounded_answers = sum(
    r["grounded"] == "PASS" for r in results
)
answered = sum(
    r["observed_action"] in ("answer", "route to support")
    for r in results
)
expected_abstentions = sum(
    r["expected_action"] == "abstain" for r in results
)
correct_abstentions = sum(
    r["expected_action"] == "abstain"
    and r["observed_action"] == "abstain"
    for r in results
)

print("\nTASK 3 - MODEL EVALUATION")
print("=" * 55)

for r in results:
    print(
        f'{r["case_id"]} | '
        f'Expected: {r["expected_action"]} | '
        f'Observed: {r["observed_action"]} | '
        f'Correct: {r["correct"]} | '
        f'Source: {r["source_id"]}'
    )

print("\nEVALUATION SUMMARY")
print("-" * 55)
print(f"Total cases: {total}")
print(f"Correct predictions: {correct}")
print(f"Incorrect predictions: {total - correct}")
print(f"Action accuracy: {correct / total * 100:.2f}%")
print(f"Answered cases: {answered}")
print(f"Grounded answers: {grounded_answers}")

if answered:
    print(
        f"Grounded answer rate: "
        f"{grounded_answers / answered * 100:.2f}%"
    )

print(f"Expected abstentions: {expected_abstentions}")
print(f"Correct abstentions: {correct_abstentions}")

if expected_abstentions:
    print(
        f"Abstention recall: "
        f"{correct_abstentions / expected_abstentions * 100:.2f}%"
    )

print("\nResults saved:", OUTPUT)
print("EVALUATION COMPLETED!")

