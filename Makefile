install:
	pip install -r requirements.txt
ingest:
	python -m src.ingestion
train:
	python -m src.train
eda:
	python -m src.eda
test:
	pytest -q
pipeline:
	python scripts/run_pipeline.py
run:
	uvicorn src.api:app --reload
