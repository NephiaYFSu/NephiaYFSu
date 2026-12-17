"""Run with Python 3 from any directory. Input is the adjacent search snapshot."""
from pathlib import Path
import csv

with Path(__file__).with_name("bol_search_snapshot.csv").open(encoding="utf-8-sig") as source:
    rows = list(csv.DictReader(source))
assert len(rows) == len({row["term"] for row in rows}) == 40
total = sum(int(row["searches"]) for row in rows)
ordered = sorted(rows, key=lambda row: int(row["searches"]), reverse=True)
leaders = sum(int(row["searches"]) for row in ordered[:3])
rising = sum(int(row["mom_percent"]) > 0 for row in rows)
print(f"Queries {len(rows)}, search occurrences {total:,}")
print(f"Top three share {leaders / total:.1%}, rising terms {rising}/{len(rows)}")
for row in ordered[:3]:
    print(row["term"], row["searches"])
hose = [row for row in rows if row["term"] in ("tuinslang", "tuinslang 25 meter", "tuinslang 50 meter")]
specific = sum(int(row["searches"]) for row in hose if "meter" in row["term"])
print(f"Length-specified hose searches {specific:,} of {sum(int(row['searches']) for row in hose):,}")

# As originally reported on bol's FY2023, FY2024, and FY2025 investor slides.
for year, net_sales_m, ebitda_m in [(2023, 2900, 151), (2024, 3100, 185), (2025, 3400, 207)]:
    print(f"FY{year} underlying EBITDA / rounded net sales: {ebitda_m / net_sales_m:.2%}")
