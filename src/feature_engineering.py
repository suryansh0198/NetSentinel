"""Feature engineering and selection pipeline for network intrusion detection."""

from typing import List, Optional
import pandas as pd
from sklearn.feature_selection import VarianceThreshold
from sklearn.preprocessing import StandardScaler, RobustScaler
from src.utils import setup_logger

logger = setup_logger(__name__)

def remove_low_variance_features(X: pd.DataFrame, threshold: float = 0.0) -> Tuple_FeatureSet:
    """Removes quasi-constant and constant features below a given variance threshold."""
    selector = VarianceThreshold(threshold=threshold)
    selector.fit(X)
    retained_cols = X.columns[selector.get_support()].tolist()
    dropped_cols = [c for c in X.columns if c not in retained_cols]
    logger.info("Removed %d zero/low variance features. Kept %d features.", len(dropped_cols), len(retained_cols))
    return X[retained_cols], retained_cols

def scale_features(X_train: pd.DataFrame, X_test: Optional[pd.DataFrame] = None, scaler_type: str = "robust"):
    """Scales feature matrices using RobustScaler (default to handle network traffic outliers) or StandardScaler."""
    scaler = RobustScaler() if scaler_type.lower() == "robust" else StandardScaler()
    X_train_scaled = pd.DataFrame(scaler.fit_transform(X_train), columns=X_train.columns, index=X_train.index)

    X_test_scaled = None
    if X_test is not None:
        X_test_scaled = pd.DataFrame(scaler.transform(X_test), columns=X_test.columns, index=X_test.index)

    return scaler, X_train_scaled, X_test_scaled
