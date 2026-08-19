import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error

FEATURES = ["day_index", "lag_1", "lag_7", "rolling_7"]

def build_features(df):
    out = df.copy().sort_values(["country", "date"])
    out["day_index"] = out.groupby("country").cumcount()
    out["lag_1"] = out.groupby("country")["value"].shift(1)
    out["lag_7"] = out.groupby("country")["value"].shift(7)
    out["rolling_7"] = out.groupby("country")["value"].transform(
        lambda s: s.shift(1).rolling(7).mean()
    )
    return out.dropna().reset_index(drop=True)

def time_split(df, test_days=21):
    cutoff = df["date"].max() - pd.Timedelta(days=test_days - 1)
    return df[df["date"] < cutoff].copy(), df[df["date"] >= cutoff].copy()

def train_candidates(train):
    models = {
        "linear_regression": LinearRegression(),
        "random_forest": RandomForestRegressor(
            n_estimators=150, max_depth=10, random_state=42, n_jobs=-1
        ),
    }
    X, y = train[FEATURES], train["value"]
    for model in models.values():
        model.fit(X, y)
    return models

def persistence_baseline(test):
    return test["lag_1"].to_numpy()

def metrics(y_true, y_pred):
    return {
        "mae": float(mean_absolute_error(y_true, y_pred)),
        "rmse": float(np.sqrt(mean_squared_error(y_true, y_pred))),
    }
