# Peer Review Checklist

- [x] API unit tests
- [x] Model unit tests
- [x] Logging unit tests
- [x] Single `pytest -q` command
- [x] Performance monitoring endpoint
- [x] Tests isolated from production files
- [x] Country-specific predictions
- [x] All-country aggregate predictions
- [x] Automated ingestion function/script
- [x] Multiple candidate models
- [x] EDA visualizations
- [x] Docker image
- [x] Baseline-vs-selected-model visualization

Run:

```bash
pytest -q
python scripts/run_pipeline.py
docker compose up --build
```
