import logging
from src.logging_config import configure_logging

def test_logger_is_configured():
    logger = configure_logging()
    assert logger.name == "forecasting"
    assert logger.handlers
    logger.info("unit-test-log-message")
    assert logger.level == logging.INFO
