"""Reproduce the five-condition main-study analyses from the *filtered* SPSS dataset.

This script does not read the unfiltered data or delete any respondents.
Individual-level research data stay on the researcher's computer and must not be uploaded.

Run:
    python analyze.py --input private_data/ys360_Su_2025_Nisa_MainStudyDataFiltered.sav

Requirements in requirements.txt; Python >= 3.10.
"""
from __future__ import annotations

import argparse
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.api as sm
import statsmodels.formula.api as smf
from statsmodels.stats.oneway import anova_oneway

LABELS = {
    0: "Neutral control", 1: "Positive memes", 2: "Positive images",
    3: "Negative memes", 4: "Negative images",
}


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input", type=Path, required=True, help="Local filtered .sav file; never upload")
    p.add_argument("--output", type=Path, default=Path("results"))
    args = p.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)

    # Read raw numeric codes; do NOT apply any saved SPSS FILTER_$ selection.
    data = pd.read_spss(args.input, convert_categoricals=False)
    if len(data) != 592:
        raise ValueError(f"Expected 592 filtered rows, received {len(data)}")
    if not {"GROUP", "DONATION"}.issubset(data.columns):
        raise KeyError("Expected GROUP and DONATION columns")
    data = data.copy()
    group_codes = pd.to_numeric(data["GROUP"], errors="raise")
    donation_codes = pd.to_numeric(data["DONATION"], errors="raise")
    if not group_codes.isin(LABELS).all():
        raise ValueError("GROUP must contain integer codes 0–4; no truncation allowed")
    if not donation_codes.isin(range(1, 7)).all():
        raise ValueError("DONATION must contain integer codes 1–6; verify source labels")
    data["group"] = group_codes.astype(int)
    data["allocation_yuan"] = donation_codes - 1
    if set(data.group.unique()) != set(LABELS):
        raise ValueError(f"Unexpected group codes: {sorted(data.group.unique())}")
    if data["allocation_yuan"].isna().any():
        raise ValueError("Missing donation outcome: report missingness explicitly, do not silently drop")
    if not data["allocation_yuan"].between(0, 5).all():
        raise ValueError("Unexpected DONATION codes; verify the survey's actual value labels")

    summary = (
        data.groupby("group")["allocation_yuan"]
        .agg(n="count", mean="mean", sd="std").reset_index()
    )
    summary.insert(1, "condition", summary.group.map(LABELS))
    summary.to_csv(args.output / "group_summary.csv", index=False)

    model = smf.ols("allocation_yuan ~ C(group)", data=data).fit()
    table = sm.stats.anova_lm(model, typ=2)
    ss_between = float(table.loc["C(group)", "sum_sq"])
    ss_error = float(table.loc["Residual", "sum_sq"])
    eta2 = ss_between / (ss_between + ss_error)
    df_num = int(table.loc["C(group)", "df"])
    df_den = int(table.loc["Residual", "df"])
    f = float(table.loc["C(group)", "F"])
    p_omni = float(table.loc["C(group)", "PR(>F)"])

    groups = [data.loc[data.group.eq(g), "allocation_yuan"].to_numpy() for g in range(5)]
    lev = stats.levene(*groups, center="median")
    welch = anova_oneway(groups, use_var="unequal")
    results = []
    for group_a in range(5):
        for group_b in range(group_a + 1, 5):
            a, b = groups[group_a], groups[group_b]
            diff = float(a.mean() - b.mean())
            pooled_se = np.sqrt(model.mse_resid * (1 / len(a) + 1 / len(b)))
            t_value = diff / pooled_se
            p_equal_bonf = min(1., 10 * float(2 * stats.t.sf(abs(t_value), df_den)))
            welch_pair = stats.ttest_ind(a, b, equal_var=False)
            p_welch_bonf = min(1., 10 * float(welch_pair.pvalue))
            results.append({
                "condition_a": LABELS[group_a],
                "condition_b": LABELS[group_b],
                "mean_difference_a_minus_b": diff,
                "bonferroni_p_equal_variance": p_equal_bonf,
                "bonferroni_p_welch": p_welch_bonf,
            })
    pd.DataFrame(results).to_csv(args.output / "all_pairwise_comparisons.csv", index=False)

    # Exploratory 2 x 2 analysis excludes control; do not treat as primary preregistered test.
    visual = data.loc[data.group.ne(0)].copy()
    visual["valence"] = np.where(visual.group.isin([1, 2]), "positive", "negative")
    visual["format"] = np.where(visual.group.isin([1, 3]), "meme", "image")
    factorial = smf.ols("allocation_yuan ~ C(valence) * C(format)", data=visual).fit()
    factorial_table = sm.stats.anova_lm(factorial, typ=2)
    factorial_table.to_csv(args.output / "exploratory_factorial_anova.csv")
    robust = factorial.get_robustcov_results(cov_type="HC3")

    print(summary.to_string(index=False))
    print(f"\nFive-condition ANOVA: F({df_num},{df_den})={f:.4f}, p={p_omni:.7g}, eta2={eta2:.4f}")
    print(f"Levene (median): statistic={lev.statistic:.4f}, p={lev.pvalue:.7g}")
    print(f"Welch ANOVA: statistic={welch.statistic:.4f}, df={welch.df}, p={welch.pvalue:.7g}")
    print("\nExploratory 2x2 (without control):")
    print(factorial_table.to_string())
    print("\nExploratory heteroskedasticity-robust coefficient tests (HC3):")
    print(robust.summary().tables[1])
    print(f"\nSaved group-level outputs to: {args.output.resolve()}")


if __name__ == "__main__":
    main()
