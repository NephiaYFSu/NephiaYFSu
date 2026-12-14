"""Plot aggregate tables only."""

from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd


def render(root=Path("results")):
    def table(name):
        return pd.read_csv(root / (name + ".csv"))

    fig, axes = plt.subplots(2, 2, figsize=(12, 8), layout="constrained")
    color = "#11746d"
    navy = "#263955"
    a, b, c, d = axes.flat
    x = table("care").query("outcome=='sales'").sort_values("rank_effect")
    labels = x.signal.str.replace("text_", "").str.replace("_", " ")
    a.hlines(labels, x.low, x.high, color=color, lw=2)
    a.scatter(x.rank_effect, labels, color=navy)
    a.axvline(0, color="gray", ls=":")
    a.set_title("Listing sales • rank effect and pointwise 95% CI")
    table("scores").pivot(index="model", columns="split", values="r2").plot.barh(
        ax=b, color=[color, navy, "#df9b48"]
    )
    b.set_title("RedNote • held-out R² on log1p likes")
    b.set_ylabel("")
    b.legend(frameon=False, loc="lower center", bbox_to_anchor=(0.5, -0.27), ncol=3)
    x = table("feedback").query("weight=='default'")
    c.barh(x.split, x.auc, color=color)
    c.axvline(0.5, ls=":", color=navy)
    c.set_title("Live feedback • ROC-AUC")
    x = table("repurchase").query("split=='test' and segment=='all'")
    d.barh(x.model, x.auc, color=navy)
    d.axvline(0.5, ls=":", color=color)
    d.set_title("90-day repurchase • ROC-AUC")
    for ax in [c, d]:
        ax.set_xlim(0, 1)
    for ax in axes.flat:
        ax.spines[["top", "right", "left"]].set_visible(False)
        ax.tick_params(length=0, pad=6)
        ax.grid(axis="x", alpha=0.15)
    return fig


if __name__ == "__main__":
    render().savefig("results/overview.png", dpi=150)
