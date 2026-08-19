from src.ingestion import ingest
from src.train import train_pipeline
from src.eda import run_eda

if __name__ == "__main__":
    ingest()
    print(train_pipeline())
    run_eda()
    print("Pipeline completed.")
