"""Data loading and initial dataset inspection module for CICIDS2017."""

from pathlib import Path
from typing import List, Optional
import pandas as pd
from src.utils import setup_logger

logger = setup_logger(__name__)

RAW_FILE_NAMES = [
    "Monday-WorkingHours.pcap_ISCX.csv",
    "Tuesday-WorkingHours.pcap_ISCX.csv",
    "Wednesday-workingHours.pcap_ISCX.csv",
    "Thursday-WorkingHours-Morning-WebAttacks.pcap_ISCX.csv",
    "Thursday-WorkingHours-Afternoon-Infilteration.pcap_ISCX.csv",
    "Friday-WorkingHours-Morning.pcap_ISCX.csv",
    "Friday-WorkingHours-Afternoon-PortScan.pcap_ISCX.csv",
    "Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv",
]

def clean_column_names(df: pd.DataFrame) -> pd.DataFrame:
    """Strips leading/trailing whitespace and standardized column naming."""
    df.columns = [col.strip() for col in df.columns]
    return df

def find_available_raw_files(data_dir: str | Path) -> List[Path]:
    """Scans raw data directory and returns available CSV files."""
    data_path = Path(data_dir)
    if not data_path.exists():
        logger.warning("Data directory does not exist: %s", data_path)
        return []
    return sorted(list(data_path.glob("*.csv")))

def load_single_csv(filepath: str | Path, nrows: Optional[int] = None) -> pd.DataFrame:
    """Loads a single CSV, sanitizing column names."""
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")
    logger.info("Loading file: %s (nrows=%s)", path.name, nrows)
    df = pd.read_csv(path, nrows=nrows, low_memory=False)
    return clean_column_names(df)

def load_dataset_summary(df: pd.DataFrame) -> dict:
    """Calculates summary statistics of the loaded dataframe."""
    return {
        "shape": df.shape,
        "columns_count": len(df.columns),
        "missing_values": int(df.isnull().sum().sum()),
        "label_distribution": df["Label"].value_counts().to_dict() if "Label" in df.columns else {}
    }
