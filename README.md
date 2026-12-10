# Student Performance Intelligence

Automated, memory-first student performance analytics platform.

- Automatic public dataset acquisition and schema validation.
- Expiring in-memory data cache.
- Data quality and outlier intelligence.
- Four regression models and five-fold cross-validation.
- Leakage-aware preprocessing.
- Interactive Streamlit and Plotly dashboard.
- Automated tests.

Run:
    streamlit run app.py

Test:
    pytest -q

No manual dataset download or Kaggle credentials required.
No persistent dataset or trained model files.
