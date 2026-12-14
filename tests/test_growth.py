import pandas as pd
import pytest
from lab.market import profit
from lab.retail import snapshot


def test_full_refund():
    assert profit(100, 0.5, 0.5, 20, 0.4, 1, 2)["contribution"] == -50
    with pytest.raises(ValueError):
        profit(100, 2, 0.5, 20, 0.4, 1, 2)


def test_followup():
    dates = pd.Timestamp("2020-07-01") + pd.to_timedelta(
        [-180, -1, 0, 89, 90], unit="D"
    )
    d = pd.DataFrame(dict(date=dates, customer=1, invoice=range(5), gross=10, units=1))
    x, y = snapshot(d, "2020-07-01")
    assert x.frequency.item() == 2 and y.item() == 20
    with pytest.raises(ValueError):
        snapshot(d.iloc[:-1], "2020-07-01")
