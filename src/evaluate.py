"""Model evaluation metrics calculation and reporting."""

from typing import Dict, Any
import numpy as np
import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

def compute_metrics(y_true, y_pred, average: str = "weighted") -> Dict[str, Any]:
    """Computes standard classification evaluation metrics."""
    return {
        "accuracy": float(accuracy_score(y_true, y_pred)),
        "precision": float(precision_score(y_true, y_pred, average=average, zero_division=0)),
        "recall": float(recall_score(y_true, y_pred, average=average, zero_division=0)),
        "f1": float(f1_score(y_true, y_pred, average=average, zero_division=0)),
        "confusion_matrix": confusion_matrix(y_true, y_pred).tolist()
    }

def format_classification_report(y_true, y_pred) -> str:
    """Returns formatted text classification report."""
    return classification_report(y_true, y_pred, zero_division=0)
