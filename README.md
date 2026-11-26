# NetSentinel: AI-Based Network Intrusion Detection System

NetSentinel is a machine-learning research prototype designed to classify benign network traffic and detect diverse attack families using the **CICIDS2017** benchmark dataset.

## Features
- **Data Engineering**: Cleans header irregularities, strips infinite/NaN values, and standardizes attack categories.
- **Multi-Model Benchmark**: Evaluates Random Forest, Decision Tree, and Logistic Regression on both binary and multiclass tasks.
- **Interactive UI**: Streamlit dashboard for dataset analytics, metric comparisons, and simulated flow prediction.
- **2018–2026 Academic References**: Grounded strictly in modern cybersecurity literature.

## Project Structure
```text
NetSentinel/
├── data/              # Dataset documentation and local storage guides
├── docs/              # System architecture & ML methodology documentation
├── notebooks/         # Exploratory data analysis and model experiment notebooks
├── src/               # Production-grade Python package modules
├── dashboard/         # Streamlit web application
├── tests/             # Unit and integration test suite
├── requirements.txt   # Pinned dependencies
└── README.md
```

## Quick Start

### 1. Environment Setup
```bash
python -m venv venv
# On Windows:
.\venv\Scripts\activate
# On Linux/macOS:
source venv/bin/activate

pip install -r requirements.txt
```

### 2. Run Tests
```bash
pytest tests/
```

### 3. Launch Dashboard
```bash
streamlit run dashboard/app.py
```

## Dataset Setup
Refer to [data/README.md](file:///d:/programming/Mywork/NetSentinal/data/README.md) for instructions on downloading and placing the CICIDS2017 CSV files.
