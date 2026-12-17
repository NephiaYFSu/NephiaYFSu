"""Summarize observed RedNote signals and plan a proposed bol experiment."""
import csv
from math import ceil, sqrt
from pathlib import Path
from statistics import NormalDist

ROOT = Path(__file__).resolve().parent


def required_per_arm(baseline, absolute_lift, alpha=0.05, power=0.80):
    treatment = baseline + absolute_lift
    pooled = (baseline + treatment) / 2
    normal = NormalDist()
    threshold = normal.inv_cdf(1 - alpha / 2) * sqrt(2 * pooled * (1 - pooled))
    spread = sqrt(baseline * (1 - baseline) + treatment * (1 - treatment))
    return ceil(((threshold + normal.inv_cdf(power) * spread) / absolute_lift) ** 2)


def main():
    with (ROOT / "rednote_2026_aggregates.csv").open(newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    print("Sampled notes:", sum(int(row["notes"]) for row in rows))
    print("Vertical, median saves, median likes, ratio of medians")
    for row in sorted(rows, key=lambda row: float(row["median_saves"]), reverse=True):
        saves = float(row["median_saves"])
        likes = float(row["median_likes"])
        print(f'{row["vertical"]}: {saves:g}, {likes:g}, {saves / likes:.3f}')
    food_ratio = 2851 / 447.5
    career_ratio = 228 / 399
    print(f"Video/nonvideo median saves: food {food_ratio:.2f}x, career {career_ratio:.2f}x")
    print("Hypothetical purchase baseline, lift in percentage points, users per arm")
    for baseline in (0.02, 0.05, 0.10):
        lift = 0.005
        print(f"{baseline:.0%}, {100 * lift:g} pp, {required_per_arm(baseline, lift):,}")


if __name__ == "__main__":
    main()
