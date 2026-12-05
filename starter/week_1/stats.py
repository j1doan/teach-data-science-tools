import csv
import sys

with open(sys.argv[1], newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

print("rows:", len(rows))
print("columns:", ", ".join(rows[0].keys()))
total = sum(float(row["rating"]) for row in rows)
print(f"mean rating: {total / len(rows):.2f}")
