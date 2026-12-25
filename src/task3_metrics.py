import csv
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
INPUT = BASE / "outputs" / "task3_evaluation_results.csv"
OUTPUT = BASE / "outputs" / "task3_performance_metrics.txt"
MATRIX = BASE / "outputs" / "task3_confusion_matrix.csv"

LABELS = ["answer", "route to support", "abstain"]

with INPUT.open(encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))

matrix = {a: {p: 0 for p in LABELS} for a in LABELS}

for row in rows:
    actual = row["expected_action"]
    predicted = row["observed_action"]
    matrix[actual][predicted] += 1

report = []
report.append("TASK 3 - PERFORMANCE EVALUATION")
report.append("=" * 45)
report.append(f"Total test cases: {len(rows)}")
report.append("")

macro_f1 = 0
weighted_f1 = 0
total_support = len(rows)

for label in LABELS:
    tp = matrix[label][label]
    fp = sum(matrix[a][label] for a in LABELS if a != label)
    fn = sum(matrix[label][p] for p in LABELS if p != label)

    precision = tp / (tp + fp) if tp + fp else 0
    recall = tp / (tp + fn) if tp + fn else 0
    f1 = (
        2 * precision * recall / (precision + recall)
        if precision + recall else 0
    )

    support = sum(matrix[label].values())

    macro_f1 += f1
    weighted_f1 += f1 * support

    report.append(f"CLASS: {label}")
    report.append(f"Precision: {precision * 100:.2f}%")
    report.append(f"Recall: {recall * 100:.2f}%")
    report.append(f"F1-score: {f1 * 100:.2f}%")
    report.append(f"Support: {support}")
    report.append("")

accuracy = sum(matrix[x][x] for x in LABELS) / total_support

report.append("OVERALL METRICS")
report.append("-" * 45)
report.append(f"Accuracy: {accuracy * 100:.2f}%")
report.append(f"Macro F1: {macro_f1 / len(LABELS) * 100:.2f}%")
report.append(f"Weighted F1: {weighted_f1 / total_support * 100:.2f}%")

report.append("")
report.append("CONFUSION MATRIX")
report.append("Rows = Expected; Columns = Predicted")
report.append("")

header = "Expected / Predicted," + ",".join(LABELS)
report.append(header)

for actual in LABELS:
    report.append(
        actual + "," +
        ",".join(str(matrix[actual][pred]) for pred in LABELS)
    )

OUTPUT.write_text("\n".join(report), encoding="utf-8")

with MATRIX.open("w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Expected / Predicted"] + LABELS)
    for actual in LABELS:
        writer.writerow(
            [actual] + [matrix[actual][pred] for pred in LABELS]
        )

print("\n".join(report))
print("\nFILES GENERATED SUCCESSFULLY!")
print("Report:", OUTPUT)
print("Confusion matrix:", MATRIX)
