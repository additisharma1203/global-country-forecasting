import json
import joblib
import pandas as pd
import matplotlib.pyplot as plt

from .config import PROCESSED_DATA, ARTIFACT_DIR, FIGURE_DIR
from .ingestion import ingest
from .model import FEATURES, build_features, time_split, train_candidates, persistence_baseline, metrics
from .logging_config import logger

def train_pipeline():
    df = ingest() if not PROCESSED_DATA.exists() else pd.read_csv(PROCESSED_DATA, parse_dates=["date"])
    featured = build_features(df)
    train, test = time_split(featured)

    models = train_candidates(train)
    results = {"baseline": metrics(test["value"], persistence_baseline(test))}
    for name, model in models.items():
        results[name] = metrics(test["value"], model.predict(test[FEATURES]))

    candidates = [name for name in results if name != "baseline"]
    best_name = min(candidates, key=lambda name: results[name]["rmse"])

    ARTIFACT_DIR.mkdir(exist_ok=True)
    joblib.dump(models[best_name], ARTIFACT_DIR / "model.joblib")
    with open(ARTIFACT_DIR / "metadata.json", "w", encoding="utf-8") as f:
        json.dump({"best_model": best_name, "features": FEATURES, "metrics": results}, f, indent=2)

    pred = models[best_name].predict(test[FEATURES])
    plt.figure(figsize=(11, 5))
    plt.plot(test["date"], test["value"], label="Actual")
    plt.plot(test["date"], persistence_baseline(test), label="Baseline")
    plt.plot(test["date"], pred, label=best_name)
    plt.title("Selected Model vs Baseline")
    plt.xlabel("Date")
    plt.ylabel("Value")
    plt.legend()
    plt.tight_layout()
    plt.savefig(FIGURE_DIR / "model_vs_baseline.png", dpi=140)
    plt.close()

    logger.info("Training completed. Selected model: %s", best_name)
    return results

if __name__ == "__main__":
    print(json.dumps(train_pipeline(), indent=2))
