"""Unit tests for preprocessing module."""

import numpy as np
import pandas as pd
from src.preprocessing import clean_infinite_and_nulls, remove_duplicates, map_labels

def test_clean_infinite_and_nulls():
    df = pd.DataFrame({
        "feat1": [1.0, np.inf, 3.0, np.nan],
        "feat2": [10.0, 20.0, 30.0, 40.0]
    })
    cleaned = clean_infinite_and_nulls(df)
    assert len(cleaned) == 2
    assert not cleaned.isnull().values.any()

def test_remove_duplicates():
    df = pd.DataFrame({
        "feat1": [1, 1, 2],
        "Label": ["BENIGN", "BENIGN", "DoS"]
    })
    dedup = remove_duplicates(df)
    assert len(dedup) == 2

def test_map_labels():
    df = pd.DataFrame({
        "Label": ["BENIGN", "FTP-Patator", "DoS Hulk"]
    })
    mapped = map_labels(df)
    assert "Binary_Label" in mapped.columns
    assert "Attack_Category" in mapped.columns
    assert mapped["Binary_Label"].tolist() == [0, 1, 1]
    assert mapped["Attack_Category"].tolist() == ["BENIGN", "Brute Force", "DoS"]
