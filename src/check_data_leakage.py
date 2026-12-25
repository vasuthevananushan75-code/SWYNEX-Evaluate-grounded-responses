import csv
import json

with open("data/practice-data.csv", encoding="utf-8-sig") as f:
    practice = list(csv.DictReader(f))

with open("data/mock-input.json", encoding="utf-8") as f:
    mock = json.load(f)

practice_questions = {x["question"].strip().lower() for x in practice}
mock_questions = {x["question"].strip().lower() for x in mock}

print("\nDATASET COMPARISON")
print("-" * 40)
print("Practice records:", len(practice))
print("Mock records:", len(mock))
print("Unique practice questions:", len(practice_questions))
print("Unique mock questions:", len(mock_questions))
print("Overlapping questions:", len(practice_questions & mock_questions))
print("Independent mock questions:", len(mock_questions - practice_questions))

print("\nMOCK INPUT EXAMPLES")
for item in mock[:6]:
    print(item["case_id"], "|", item["question"], "|", item["expected_action"])
