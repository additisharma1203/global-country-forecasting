import logging
from pathlib import Path
from .config import LOG_DIR, LOG_LEVEL

def configure_logging():
    logger = logging.getLogger("forecasting")
    logger.setLevel(getattr(logging, LOG_LEVEL.upper(), logging.INFO))
    if logger.handlers:
        return logger

    formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(name)s | %(message)s")
    console = logging.StreamHandler()
    console.setFormatter(formatter)
    file_handler = logging.FileHandler(Path(LOG_DIR) / "application.log")
    file_handler.setFormatter(formatter)
    logger.addHandler(console)
    logger.addHandler(file_handler)
    logger.propagate = False
    return logger

logger = configure_logging()
