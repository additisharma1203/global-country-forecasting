import pandas as pd
import pytest
from fastapi.testclient import TestClient

@pytest.fixture
def isolated_data():
    rows = []
    dates = pd.date_range("2025-01-01", periods=20, freq="D")
    for country, base in [("India", 100), ("Japan", 150)]:
        for i, date in enumerate(dates):
            rows.append({"date": date, "country": country, "value": base + i * 3})
    return pd.DataFrame(rows)

@pytest.fixture
def api_client(monkeypatch, isolated_data):
    import src.api as api
    from sklearn.linear_model import LinearRegression
    from src.model import build_features, FEATURES

    featured = build_features(isolated_data)
    model = LinearRegression().fit(featured[FEATURES], featured["value"])

    monkeypatch.setattr(api, "DATA", isolated_data)
    monkeypatch.setattr(api, "MODEL", model)
    return TestClient(api.app)
