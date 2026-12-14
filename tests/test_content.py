import pandas as pd
import pytest
from lab import coding, care, red


def test_units():
    assert care.magnitude("1.2万+") == 12000
    with pytest.raises(ValueError):
        care.magnitude("approx")
    a = pd.DataFrame(
        dict(
            analysis_listing_key=list("aabb"),
            signal=[1, 1, 1, 0],
            sales=[10, 20, 30, 40],
        )
    )
    assert care.grouped(a, "signal", "sales").sales.tolist() == [15]


def test_uncertainty():
    assert coding.bounds(pd.DataFrame([{"risk": 1, "opaque": 0}])).values.tolist() == [
        [20, 85]
    ]
    m, e = coding.agreement(pd.DataFrame(dict(human=[1, 0, 1], assisted=[1, 0, 0])))
    assert len(e) == 1 and m["f1"] == pytest.approx(2 / 3)


def test_shots():
    x = pd.DataFrame(
        dict(
            start=[0, 2],
            end=[2, 4],
            source="human",
            ai_basis="unknown",
            modality="video",
            hook="question",
            emotion=["negative", "neutral"],
            product=[0, 1],
        )
    )
    assert coding.timeline(x)["first_seconds"]["product"] == 2
    x.loc[1, "start"] = 1
    with pytest.raises(ValueError):
        coding.timeline(x)


def test_holdout():
    d = pd.DataFrame(
        dict(
            day=pd.date_range("2026-01-01", periods=10), author_hash=list("ABCDEFGHAZ")
        )
    )
    for name, i, j in red.splits(d):
        assert len(j)
        if name != "author":
            assert d.day[i].max() < d.day[j].min()
        if name != "time":
            assert set(d.author_hash[i]).isdisjoint(d.author_hash[j])
