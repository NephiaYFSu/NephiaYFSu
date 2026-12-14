import numpy as np
import pandas as pd
import pytest
import evaluation as ev


def test_mde():
    assert ev.required_n(0.1, ev.mde(2000, 0.1)) <= 2000
    with pytest.raises(ValueError):
        ev.mde(-1, 0.1)


def test_cuped():
    assert np.allclose(ev.cuped([2, 4], [1, 2]), [3, 3])
    with pytest.raises(ValueError):
        ev.cuped([1, 2], [1, 1])


def test_interval():
    assert np.allclose(ev.interval([1, 1], [3, 3]), [2, 2])
    with pytest.raises(ValueError):
        ev.interval([1], [2, 2])


def test_monitoring():
    assert ev.looks([0.02, 0.01], 3).tolist() == [False, True]
    with pytest.raises(ValueError):
        ev.looks([0.01, 0.02], 1)


def test_hte():
    x = pd.DataFrame(dict(unit=range(40), arm=[0, 1] * 20, segment=[0, 0, 1, 1] * 10))
    x["y"] = x.arm * x.segment
    assert ev.heterogeneity(x)["delta"] == pytest.approx(1)
    with pytest.raises(ValueError):
        ev.heterogeneity(x.iloc[:4])


def test_guard():
    ev.guard([1], [2], ["2020-01-01"], "2020-01-01")
    for u, date in [(1, "2019"), (2, "2021")]:
        with pytest.raises(ValueError):
            ev.guard([1], [u], [date], "2020")


def test_cost():
    r = ev.evaluate([0, 1], [0.2, 0.7], 1, 2)
    assert r["cost"] == 0 and r["auc"] == r["ap"] == 1
    assert r["brier"] == pytest.approx(0.065)
    assert len(r["calibration"]) == 2
    with pytest.raises(ValueError):
        ev.evaluate([0, 1], [0.3, 1.1], 1, 2)


def test_holm_country():
    result=ev.ab_test(ev.simulate_users())
    countries=result.iloc[1:].sort_values('p_value')
    assert (countries.p_holm_country>=countries.p_value).all()
    assert countries.p_holm_country.is_monotonic_increasing
