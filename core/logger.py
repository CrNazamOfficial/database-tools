import logging
from pathlib import Path

def setup_logger(directory):
    p = Path(directory)
    p.mkdir(parents=True, exist_ok=True)
    logger = logging.getLogger("database_tools")
    logger.setLevel(logging.INFO)
    if not logger.handlers:
        handler = logging.FileHandler(p / "application.log", encoding="utf-8")
        handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
        logger.addHandler(handler)
    return logger
