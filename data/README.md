# NetSentinel Data Directory

This directory manages datasets for NetSentinel.

## Directory Structure
- `raw/`: Place original unzipped CICIDS2017 CSV files here.
- `processed/`: Saved clean, sampled, and preprocessed datasets (e.g., `cicids2017_cleaned_sample.parquet` or `.csv`).

## Obtaining CICIDS2017
CICIDS2017 (Canadian Institute for Cybersecurity Intrusion Detection System 2017) can be obtained from:
- Official UNB CIC website: [UNB CICIDS2017 Dataset](https://www.unb.ca/cic/datasets/ids-2017.html)
- Kaggle mirror: [CICIDS2017 on Kaggle](https://www.kaggle.com/datasets/cicdataset/cicids2017)

## Expected Files in `data/raw/`
- `Monday-WorkingHours.pcap_ISCX.csv` (Benign traffic baseline)
- `Tuesday-WorkingHours.pcap_ISCX.csv` (FTP-Patator, SSH-Patator)
- `Wednesday-workingHours.pcap_ISCX.csv` (DoS / Heartbleed: DoS slowloris, DoS Slowhttptest, DoS Hulk, DoS GoldenEye, Heartbleed)
- `Thursday-WorkingHours-Morning-WebAttacks.pcap_ISCX.csv` (Web Attack: Brute Force, XSS, Sql Injection)
- `Thursday-WorkingHours-Afternoon-Infilteration.pcap_ISCX.csv` (Infiltration)
- `Friday-WorkingHours-Morning.pcap_ISCX.csv` (Botnet ARES)
- `Friday-WorkingHours-Afternoon-PortScan.pcap_ISCX.csv` (PortScan)
- `Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv` (DDoS)

## Validation and Integrity
Use `src/data_loader.py` to inspect column headers, confirm presence of files, strip column leading/trailing whitespace, and check for missing/infinite values.
Do not commit raw CSV files to GitHub.
