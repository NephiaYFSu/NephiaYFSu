"""Non-exclusive annotations. Unknown evidence stays missing."""

import numpy as np
import pandas as pd
from sklearn.metrics import precision_recall_fscore_support, cohen_kappa_score

rubric = {
    "safety": "explicit food, sleep, bodily safety or protection need",
    "attachment": "bond, separation or companionship",
    "identity": "good-owner status or public approval",
    "growth": "skill mastery or enrichment goal",
    "risk": "harm linked to a situation",
    "anxiety": "threat escalates if no action is taken",
    "regret": "future self-blame or missed prevention",
    "duty": "owner morally obliged to act",
    "urgency": "deadline or limited stock",
    "proof": "peer count or testimonial",
    "authority": "expert title or institutional endorsement",
    "comparison": "alternative explicitly evaluated",
    "relief": "distress resolves or reassurance offered",
    "problem": "ordinary behavior recast as symptomatic",
    "distress": "observable distress cue, independent of production method",
    "mixed": "documented generated and recorded segments",
    "unsupported": "health certainty exceeds documented evidence",
    "opaque": "confirmed synthetic segment lacks disclosure",
    "attack": "competitor disparaged",
    "product": "product shown or named",
    "cta": "explicit action request",
    "brand": "focal brand visible or spoken",
    "competitor": "rival visible or spoken",
}
weights = dict(risk=20, unsupported=30, opaque=15, anxiety=20, attack=15)


def bounds(d):
    x = d.reindex(columns=weights)
    if not x.stack().isin([0, 1]).all():
        raise ValueError("Use 0, 1 or missing")
    return pd.DataFrame(
        {
            k: x.astype(float).fillna(i).mul(pd.Series(weights)).sum(axis=1)
            for i, k in enumerate(["lower", "upper"])
        }
    )


def timeline(d):
    """One coder, one creative. Each shot can link several modalities."""
    d = d.sort_values("start")
    if (
        d.empty
        or not np.isfinite(d[["start", "end"]]).all().all()
        or (d.start < 0).any()
        or (d.end <= d.start).any()
        or (d.start < d.end.shift()).any()
    ):
        raise ValueError("Check shot order")
    if (
        not d.source.isin(["human", "assisted", "observed", "inferred"]).all()
        or d.source.nunique() != 1
    ):
        raise ValueError("Separate coding tracks")
    if not d.ai_basis.isin(["platform", "documented", "suspected", "unknown"]).all():
        raise ValueError("Evidence required")
    if not d.modality.isin(["image", "video", "subtitle", "text", "combined"]).all():
        raise ValueError("Unknown modality")
    codes = d.reindex(columns=rubric)
    if not codes.stack().isin([0, 1]).all():
        raise ValueError("Invalid code")
    return dict(
        hook=d.hook.iloc[0],
        emotion=d.emotion.tolist(),
        positive_shots=codes.sum(min_count=1).to_dict(),
        coverage=codes.count().to_dict(),
        first_seconds={
            c: d.start[codes[c] == 1].min() for c in ["risk", "product", "cta"]
        },
    )


def agreement(d):
    if not d.index.is_unique:
        raise ValueError("Pair unique units first")
    z = d[["human", "assisted"]].dropna()
    if not z.stack().isin([0, 1]).all() or z.human.nunique() != 2:
        raise ValueError("Need both human classes")
    p, r, f, _ = precision_recall_fscore_support(
        z.human, z.assisted, average="binary", zero_division=0
    )
    return (
        dict(
            n=len(z),
            precision=p,
            recall=r,
            f1=f,
            kappa=cohen_kappa_score(z.human, z.assisted),
        ),
        z[z.human != z.assisted],
    )
