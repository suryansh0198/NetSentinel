"""Utility helpers for logging, directories, and persistence."""

from pathlib import Path
import logging
import joblib

def setup_logger(name: str = "netsentinel", log_level: int = logging.INFO) -> logging.Logger:
    """Configures and returns a formatted console logger."""
    logger = logging.getLogger(name)
    if not logger.handlers:
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            "[%(asctime)s] [%(levelname)s] [%(name)s]: %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        logger.setLevel(log_level)
    return logger

def save_artifact(obj, filepath: str | Path) -> None:
    """Serializes a Python object / model using joblib."""
    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(obj, path)

def load_artifact(filepath: str | Path):
    """Loads a serialized object / model from disk."""
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"Artifact not found: {path}")
    return joblib.load(path)
