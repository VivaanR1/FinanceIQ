# FinanceIQ

A financial analytics web application built with Python that transforms raw financial transactions into actionable spending insights.

## Features

- CSV transaction uploads and input validation
- Automatic expense categorization
- Interactive financial dashboards
- Monthly spending analysis
- Recurring subscription detection
- Statistical anomaly detection
- Local SQLite database integration

## Technology Stack

- Python — Application logic
- Pandas — Data processing
- Streamlit — Web interface
- Plotly — Interactive visualizations
- SQLite — Persistent local storage

## Algorithms

**Transaction Classification:** Dictionary-based merchant categorization.

**Subscription Detection:** Identifies potential recurring payments by detecting identical transaction amounts across multiple months.

**Anomaly Detection:** Flags transactions exceeding the mean transaction amount plus two standard deviations.

## Run Locally

```bash
pip install -r requirements.txt
python -m streamlit run app.py
```

## Privacy and Limitations

The sample dataset contains fictional financial transactions. The public demo disables persistent transaction storage. Subscription and anomaly detection use simple heuristics and do not guarantee accurate subscription or fraud identification.

## Author

Vivaan Ravji