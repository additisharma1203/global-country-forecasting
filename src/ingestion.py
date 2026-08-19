from pathlib import Path
import numpy as np
import pandas as pd
from .config import RAW_DATA, PROCESSED_DATA
from .logging_config import logger

COUNTRIES = ["India", "United States", "Germany", "Brazil", "Japan"]

def create_demo_source(path=RAW_DATA, days=180, seed=42):
    """Create deterministic demo data so the repository runs without external credentials."""
    rng = np.random.default_rng(seed)
    dates = pd.date_range("2024-01-01", periods=days, freq="D")
    rows = []
    for idx, country in enumerate(COUNTRIES):
        base = 1000 + idx * 350
        trend = np.linspace(0, 850 + idx * 100, days)
        seasonal = 90 * np.sin(np.arange(days) / 9.0 + idx)
        noise = rng.normal(0, 35 + idx * 4, days)
        values = np.maximum(base + trend + seasonal + noise, 1).round().astype(int)
        rows.extend({"date": d, "country": country, "value": int(v)}
                    for d, v in zip(dates, values))
    df = pd.DataFrame(rows)
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)
    logger.info("Created demo source data: %s rows", len(df))
    return df

def validate(df):
    required = {"date", "country", "value"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")
    if df.empty:
        raise ValueError("Input data is empty")
    if df["country"].isna().any() or df["date"].isna().any():
        raise ValueError("country/date cannot contain nulls")
    if (df["value"] < 0).any():
        raise ValueError("value cannot be negative")

def ingest(source=RAW_DATA, destination=PROCESSED_DATA):
    if not source.exists():
        create_demo_source(source)
    df = pd.read_csv(source, parse_dates=["date"])
    validate(df)
    df = df.sort_values(["country", "date"]).reset_index(drop=True)
    destination.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(destination, index=False)
    logger.info("Ingestion completed: %s rows -> %s", len(df), destination)
    return df

if __name__ == "__main__":
    ingest()
