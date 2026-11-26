# NetSentinel Architecture

```mermaid
flowchart TD
    A[CICIDS2017 Raw CSV Files] --> B[Data Loader: Strip Whitespace & Schema Check]
    B --> C[Preprocessing: Inf/NaN Drop, Dedup, Label Harmonization]
    C --> D[Feature Engineering: Variance Filtering & Robust Scaling]
    D --> E[Model Benchmarking: RF, DT, Logistic Regression]
    E --> F[Evaluation: Accuracy, Precision, Recall, F1, Conf Matrix]
    F --> G[Saved Model & Scaler Artifacts]
    G --> H[Streamlit Interactive Dashboard]
```

## Modular Components
- **`src/data_loader.py`**: Safe CSV streaming, header standardization, and dataset integrity checks.
- **`src/preprocessing.py`**: Cleans anomalies, handles infinity/NaNs, removes duplicates, and maps granular classes into standard attack families.
- **`src/feature_engineering.py`**: Removes zero-variance features and performs robust outlier scaling.
- **`src/train.py` & `src/evaluate.py`**: Model training and multi-metric validation.
- **`dashboard/app.py`**: Visual presentation of model performance and flow inspection.
