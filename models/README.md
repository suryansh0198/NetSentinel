# NetSentinel Trained Models Directory

This directory stores serialized models, scalers, and selected feature list artifacts.

## Stored Artifacts (Generated after running training pipeline)
- `model_binary.joblib`: Serialized binary classification model (Benign vs Malicious).
- `model_multiclass.joblib`: Serialized multiclass attack classifier.
- `scaler.joblib`: Fitted feature scaler (`RobustScaler` or `StandardScaler`).
- `selected_features.joblib`: Python list of retained feature names after variance thresholding.

Do not commit large model weights to the Git repository.
