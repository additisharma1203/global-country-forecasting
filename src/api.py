import time
import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException, Query, Request
from fastapi.responses import JSONResponse

from .config import PROCESSED_DATA, ARTIFACT_DIR
from .model import FEATURES, build_features
from .monitoring import monitor
from .logging_config import logger

app = FastAPI(
    title="Global Country Forecasting API",
    version="1.0.0",
    description="Forecast country-specific or all-country aggregate time series."
)

DATA = pd.read_csv(PROCESSED_DATA, parse_dates=["date"]) if PROCESSED_DATA.exists() else pd.DataFrame()
MODEL_PATH = ARTIFACT_DIR / "model.joblib"
MODEL = joblib.load(MODEL_PATH) if MODEL_PATH.exists() else None

@app.middleware("http")
async def performance_middleware(request: Request, call_next):
    started = time.perf_counter()
    error = False
    try:
        response = await call_next(request)
        error = response.status_code >= 400
        return response
    except Exception:
        error = True
        raise
    finally:
        monitor.record(request.url.path, time.perf_counter() - started, error)

@app.get("/health")
def health():
    return {"status": "ok", "model_loaded": MODEL is not None, "data_loaded": not DATA.empty}

@app.get("/countries")
def countries():
    if DATA.empty:
        raise HTTPException(503, "Data is not loaded")
    return {"countries": sorted(DATA["country"].unique().tolist())}

def _forecast(country, horizon):
    if DATA.empty or MODEL is None:
        raise HTTPException(503, "Run ingestion and training before prediction")

    if country.lower() == "all":
        history = DATA.groupby("date", as_index=False)["value"].sum()
        history["country"] = "all"
    else:
        matches = DATA[DATA["country"].str.lower() == country.lower()]
        if matches.empty:
            raise HTTPException(404, f"Unknown country: {country}")
        history = matches[["date", "country", "value"]].copy()

    working = history.sort_values("date").copy()
    last_date = working["date"].max()
    predictions = []

    for _ in range(horizon):
        next_date = last_date + pd.Timedelta(days=1)
        temp = pd.concat([
            working,
            pd.DataFrame([{"date": next_date, "country": country, "value": working.iloc[-1]["value"]}])
        ], ignore_index=True)

        features = build_features(temp)
        row = features.iloc[-1]
        pred = float(MODEL.predict(pd.DataFrame([row[FEATURES]]))[0])
        predictions.append({"date": next_date.date().isoformat(), "prediction": round(pred, 2)})

        working = pd.concat([
            working,
            pd.DataFrame([{"date": next_date, "country": country, "value": pred}])
        ], ignore_index=True)
        last_date = next_date

    return {"country": country, "horizon": horizon, "predictions": predictions}

@app.get("/predict")
def predict(
    country: str = Query(..., description="Country name or 'all'"),
    horizon: int = Query(7, ge=1, le=30)
):
    logger.info("Prediction requested for country=%s horizon=%s", country, horizon)
    return _forecast(country, horizon)

@app.get("/metrics")
def performance_metrics():
    return monitor.snapshot()

@app.exception_handler(Exception)
async def generic_exception_handler(request: Request, exc: Exception):
    logger.exception("Unhandled API error")
    return JSONResponse(status_code=500, content={"detail": "Internal server error"})
