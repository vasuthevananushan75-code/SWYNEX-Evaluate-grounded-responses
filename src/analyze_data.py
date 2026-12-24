import csv
from collections import defaultdict
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "data" / "practice-data.csv"
OUTPUT_FILE = BASE_DIR / "outputs" / "intent_matrix.csv"

INTENT_DESCRIPTIONS = {
    "password reset": "User needs help resetting account access.",
    "billing question": "User needs assistance reviewing an invoice.",
    "unknown request": "Request has no verified answer or asks for another user's record."
}

def create_intent_matrix():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"Input file not found: {INPUT_FILE}")

    grouped = defaultdict(list)

    with INPUT_FILE.open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        required_fields = {
            "case_id", "intent", "question",
            "reference_answer", "expected_action"
        }

        if not required_fields.issubset(reader.fieldnames or []):
            raise ValueError("Input CSV is missing required columns.")

        for row in reader:
            if not all(row.get(field, "").strip() for field in required_fields):
                raise ValueError(f"Missing value detected in case: {row.get('case_id')}")

            grouped[row["intent"]].append(row)

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT_FILE.open("w", encoding="utf-8-sig", newline="") as file:
        fieldnames = [
            "intent",
            "description",
            "record_count",
            "representative_question",
            "reference_answer",
            "expected_action"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for intent, records in sorted(grouped.items()):
            actions = {row["expected_action"] for row in records}
            answers = {row["reference_answer"] for row in records}

            if len(actions) != 1 or len(answers) != 1:
                raise ValueError(f"Inconsistent answers or actions for: {intent}")

            writer.writerow({
                "intent": intent,
                "description": INTENT_DESCRIPTIONS.get(
                    intent, "Description requires review."
                ),
                "record_count": len(records),
                "representative_question": records[0]["question"],
                "reference_answer": records[0]["reference_answer"],
                "expected_action": records[0]["expected_action"]
            })

    print("INTENT ANALYSIS COMPLETED")
    print("-" * 40)
    print(f"Total records: {sum(map(len, grouped.values()))}")
    print(f"Unique intents: {len(grouped)}")

    for intent, records in sorted(grouped.items()):
        print(f"{intent}: {len(records)} records")

    print(f"\nIntent matrix saved to: {OUTPUT_FILE}")

if __name__ == "__main__":
    create_intent_matrix()
