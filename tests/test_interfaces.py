from pathlib import Path
import sys
import pytest
import pandas as pd
from streamlit.testing.v1 import AppTest
from lab import pixel

root = Path("portfolio/pixel-tablet")
sys.path.insert(0, str(root.resolve()))
from human_factors import design_scenario


def test_independent_indices():
    a = design_scenario(120, 30, 3, 100, 10)
    assert a["relative_change"] == 0.1 and a["decision_bits"] == 2
    assert a["movement_bits"] > design_scenario(120, 60, 3, 100, 10)["movement_bits"]
    with pytest.raises(ValueError):
        design_scenario(1, 0, 1, 1, 1)


def test_rating_sign(tmp_path):
    pixel.run(root, tmp_path)
    assert pd.read_csv(tmp_path / "ratings_delta.csv").dock_minus_standalone.lt(0).all()


@pytest.mark.parametrize(
    "app", ["lab/dashboard.py", "lab/simulator.py", str(root / "scenario.py")]
)
def test_app(app, monkeypatch):
    monkeypatch.setattr(sys, "argv", [app])
    page = AppTest.from_file(str(Path(app).resolve())).run(timeout=20)
    assert not page.exception


def test_synthetic_filters(monkeypatch):
    app = "lab/dashboard.py"
    monkeypatch.setattr(sys, "argv", [app])
    page = AppTest.from_file(str(Path(app).resolve())).run(timeout=20)
    page.checkbox[0].check().run(timeout=20)
    page.selectbox[0].select("Channel A").run(timeout=20)
    assert not page.exception and int(page.metric[0].value) > 0
