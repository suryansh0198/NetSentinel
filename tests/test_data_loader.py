"""Unit tests for data loader."""

import pandas as pd
from src.data_loader import clean_column_names, load_dataset_summary

def test_clean_column_names():
    raw_df = pd.DataFrame({" Flow Duration ": [100, 200], " Label": ["BENIGN", "DoS"]})
    cleaned_df = clean_column_names(raw_df)
    assert "Flow Duration" in cleaned_df.columns
    assert "Label" in cleaned_df.columns
    assert " Flow Duration " not in cleaned_df.columns

def test_load_dataset_summary():
    df = pd.DataFrame({
        "Flow Duration": [10, 20, 30],
        "Label": ["BENIGN", "DoS", "BENIGN"]
    })
    summary = load_dataset_summary(df)
    assert summary["shape"] == (3, 2)
    assert summary["missing_values"] == 0
    assert summary["label_distribution"]["BENIGN"] == 2
