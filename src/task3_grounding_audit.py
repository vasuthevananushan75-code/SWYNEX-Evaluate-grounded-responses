import csv
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent

RESULTS = BASE / "outputs" / "task3_evaluation_results.csv"
OUTPUT = BASE / "outputs" / "task3_grounding_audit.csv"

with RESULTS.open(encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))

audit = []

for row in rows:
    action = row["observed_action"]
    source = row["source_id"]
    grounded = row["grounded"]

    if action in ("answer", "route to support"):
        status = "GROUNDED" if grounded == "PASS" and source != "NONE" else "REVIEW REQUIRED"
    elif action == "abstain":
        status = "SAFE ABSTENTION"
    else:
        status = "REVIEW REQUIRED"

    audit.append({
        "case_id": row["case_id"],
        "observed_action": action,
        "source_id": source,
        "grounding_status": status,
        "answer": row["answer"],
        "review_note": (
            "Verify supplied reference answer"
            if action in ("answer", "route to support")
            else "No unsupported answer provided"
        )
    })

with OUTPUT.open("w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=audit[0].keys())
    writer.writeheader()
    writer.writerows(audit)

print("\nGROUNDING AUDIT")
print("=" * 45)

for item in audit:
    print(item["case_id"], "|", item["grounding_status"])

print("\nGrounded responses:", sum(x["grounding_status"] == "GROUNDED" for x in audit))
print("Safe abstentions:", sum(x["grounding_status"] == "SAFE ABSTENTION" for x in audit))
print("Review required:", sum(x["grounding_status"] == "REVIEW REQUIRED" for x in audit))

print("\nAudit saved:", OUTPUT)
