import numpy as np
from sklearn.linear_model import LinearRegression
from src.model import build_features, metrics, FEATURES, persistence_baseline

def test_feature_builder_creates_expected_features(isolated_data):
    featured = build_features(isolated_data)
    assert set(FEATURES).issubset(featured.columns)
    assert len(featured) < len(isolated_data)

def test_model_can_fit_and_predict(isolated_data):
    featured = build_features(isolated_data)
    model = LinearRegression().fit(featured[FEATURES], featured["value"])
    predictions = model.predict(featured[FEATURES])
    assert len(predictions) == len(featured)
    assert np.isfinite(predictions).all()

def test_baseline_and_metrics(isolated_data):
    featured = build_features(isolated_data)
    result = metrics(featured["value"], persistence_baseline(featured))
    assert result["mae"] >= 0
    assert result["rmse"] >= 0
