from fastapi.testclient import TestClient

from api.main import app

client = TestClient(app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_hhi_basic():
    import pandas as pd

    from minerals_risk.features import hhi

    s = pd.Series([1.0])
    assert hhi(s) == 1.0
    s = pd.Series([0.5, 0.5])
    assert abs(hhi(s) - 0.5) < 1e-9


def test_substitution_paths():
    from minerals_risk.models import substitution_paths

    paths = substitution_paths("Ga", k=3)
    assert len(paths) >= 1
    assert all("path" in p for p in paths)


def test_panel_deterministic():
    from minerals_risk.data import generate_panel

    a = generate_panel(years=(2020, 2021), seed=42, flows_per_mineral_year=5)
    b = generate_panel(years=(2020, 2021), seed=42, flows_per_mineral_year=5)
    assert (a == b).all().all()
