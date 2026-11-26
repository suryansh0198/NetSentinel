"""Model training pipeline comparing multiple machine learning algorithms."""

from typing import Dict, Any
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

from src.utils import setup_logger, save_artifact
from src.evaluate import compute_metrics

logger = setup_logger(__name__)

def get_candidate_models(random_state: int = 42) -> Dict[str, Any]:
    """Returns baseline candidate classifiers for benchmarking."""
    return {
        "DecisionTree": DecisionTreeClassifier(max_depth=15, random_state=random_state),
        "RandomForest": RandomForestClassifier(n_estimators=100, max_depth=15, n_jobs=-1, random_state=random_state),
        "LogisticRegression": LogisticRegression(max_iter=1000, random_state=random_state)
    }

def train_and_evaluate_models(X_train, X_test, y_train, y_test) -> Dict[str, Dict[str, Any]]:
    """Trains candidate models and returns performance comparisons."""
    models = get_candidate_models()
    results = {}

    for name, model in models.items():
        logger.info("Training %s...", name)
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        metrics = compute_metrics(y_test, y_pred)
        logger.info("%s - Acc: %.4f, F1: %.4f", name, metrics["accuracy"], metrics["f1"])
        results[name] = {
            "model": model,
            "metrics": metrics
        }
    return results
