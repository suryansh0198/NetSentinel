"""Data preprocessing pipeline: handles NaNs, infinities, duplicates, and label grouping."""

from typing import Dict, List, Tuple
import numpy as np
import pandas as pd
from src.utils import setup_logger

logger = setup_logger(__name__)

ATTACK_FAMILY_MAPPING: Dict[str, str] = {
    "BENIGN": "BENIGN",
    "DDoS": "DDoS",
    "PortScan": "PortScan",
    "Bot": "Botnet",
    "Infiltration": "Infiltration",
    "Heartbleed": "Heartbleed",
    "FTP-Patator": "Brute Force",
    "SSH-Patator": "Brute Force",
    "DoS slowloris": "DoS",
    "DoS Slowhttptest": "DoS",
    "DoS Hulk": "DoS",
    "DoS GoldenEye": "DoS",
    "Web Attack  Brute Force": "Web Attack",
    "Web Attack  XSS": "Web Attack",
    "Web Attack  Sql Injection": "Web Attack",
    "Web Attack - Brute Force": "Web Attack",
    "Web Attack - XSS": "Web Attack",
    "Web Attack - Sql Injection": "Web Attack",
}

def clean_infinite_and_nulls(df: pd.DataFrame) -> pd.DataFrame:
    """Replaces infinite values with NaN and drops null rows."""
    initial_len = len(df)
    df = df.replace([np.inf, -np.inf], np.nan)
    df = df.dropna()
    dropped = initial_len - len(df)
    logger.info("Dropped %d rows containing NaN or Infinite values.", dropped)
    return df

def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    """Removes duplicate rows while keeping the first occurrence."""
    initial_len = len(df)
    df = df.drop_duplicates()
    dropped = initial_len - len(df)
    logger.info("Dropped %d duplicate rows.", dropped)
    return df

def map_labels(df: pd.DataFrame, label_col: str = "Label") -> pd.DataFrame:
    """Standardizes fine-grained attack labels into primary attack categories."""
    if label_col not in df.columns:
        raise KeyError(f"Column '{label_col}' not found in dataframe.")
    df = df.copy()
    cleaned_label_series = df[label_col].astype(str).str.strip()
    df["Binary_Label"] = cleaned_label_series.apply(lambda x: 0 if x.upper() == "BENIGN" else 1)
    df["Attack_Category"] = cleaned_label_series.map(ATTACK_FAMILY_MAPPING).fillna("Other")
    return df

def split_features_and_targets(df: pd.DataFrame) -> Tuple[pd.DataFrame, pd.Series, pd.Series]:
    """Splits dataframe into feature matrix X, binary target y_bin, and multiclass target y_multi."""
    target_cols = [c for c in ["Label", "Binary_Label", "Attack_Category"] if c in df.columns]
    feature_cols = [c for c in df.columns if c not in target_cols]

    numeric_df = df[feature_cols].select_dtypes(include=[np.number])
    y_bin = df["Binary_Label"] if "Binary_Label" in df.columns else None
    y_multi = df["Attack_Category"] if "Attack_Category" in df.columns else None

    return numeric_df, y_bin, y_multi
