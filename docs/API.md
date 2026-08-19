# API Reference

## GET /health
Returns service/model/data readiness.

## GET /countries
Returns available country names.

## GET /predict
Parameters:
- `country`: country name or `all`
- `horizon`: integer from 1 to 30

Examples:
- `/predict?country=India&horizon=7`
- `/predict?country=all&horizon=7`

## GET /metrics
Returns request count, error count and average latency by endpoint.
