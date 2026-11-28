import logging
import os
from pathlib import Path


def get_logger(name: str) -> logging.Logger:
    logger = logging.getLogger(name)
    if not logger.handlers:
        logger.setLevel(logging.INFO)
        log_dir = Path("reports/logs")
        log_dir.mkdir(parents=True, exist_ok=True)

        worker_id = os.getenv("PYTEST_XDIST_WORKER", "master")
        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"
        )

        file_handler = logging.FileHandler(log_dir / f"execution_{worker_id}.log")
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger
