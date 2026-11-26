"""Inference and attack classification prediction module."""

from pathlib import Path
from typing import Union
import pandas as pd
import numpy as np
from src.utils import load_artifact

class NetSentinelPredictor:
    """Predictor wrapper for loaded models, scalers, and feature lists."""
    def __init__(self, model_path: Union[str, Path], scaler_path: Union[str, Path] = None, feature_names_path: Union[str, Path] = None):
        self.model = load_artifact(model_path)
        self.scaler = load_artifact(scaler_path) if scaler_path and Path(scaler_path).exists() else None
        self.feature_names = load_artifact(feature_names_path) if feature_names_path and Path(feature_names_path).exists() else None

    def predict(self, sample_df: pd.DataFrame) -> np.ndarray:
        """Runs inference on a prepared network flow feature dataframe."""
        df = sample_df.copy()
        if self.feature_names is not None:
            df = df[[col for col in self.feature_names if col in df.columns]]
        if self.scaler is not None:
            features = self.scaler.transform(df)
        else:
            features = df.values
        return self.model.predict(features)
