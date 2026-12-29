"""Check selected reported results from the packaged figure tables using Python 3."""
import csv
from pathlib import Path
from math import isclose

folder = Path(__file__).resolve().parent
def table(name):
    with (folder / "figures" / (name + ".csv")).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))

def check(label, observed, expected):
    if not isclose(observed, expected, rel_tol=0, abs_tol=0.005):
        raise ValueError(f"{label} gave {observed}, expected {expected}")
    print(label, observed)

scores = {}
for row in table("fig1_schedules"):
    key = row["study"], row["method"]
    scores[key] = 200 * float(row["hits"]) / (float(row["calls"]) + float(row["targets"]))
    check(str(key), scores[key], float(row["f1"]))
studies = ("GSE107011", "GSE60424", "airway", "SRP212956")
diff = [scores[s,"reciprocal_distinct"] - scores[s,"held"] for s in studies]
check("Minimum change in points", min(diff), 9.39)
check("Maximum change in points", max(diff), 17.15)
