from pathlib import Path
import os

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
RAW_DATA = DATA_DIR / "raw" / "country_cases.csv"
PROCESSED_DATA = DATA_DIR / "processed" / "country_cases_processed.csv"
ARTIFACT_DIR = ROOT / "artifacts"
FIGURE_DIR = ROOT / "figures"
LOG_DIR = ROOT / "logs"

for directory in [RAW_DATA.parent, PROCESSED_DATA.parent, ARTIFACT_DIR, FIGURE_DIR, LOG_DIR]:
    directory.mkdir(parents=True, exist_ok=True)

LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
