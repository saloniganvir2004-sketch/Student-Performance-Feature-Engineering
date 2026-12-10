import pandas as pd
import requests
from io import BytesIO
import streamlit as st

URL = "https://raw.githubusercontent.com/NadavKiani/Students-Performance-in-Exams/master/StudentsPerformance.csv"
REQUIRED = ["gender","race/ethnicity","parental level of education","lunch",
            "test preparation course","math score","reading score","writing score"]

@st.cache_data(ttl=1800, max_entries=1)
def load_data():
    r = requests.get(URL, timeout=25)
    r.raise_for_status()
    df = pd.read_csv(BytesIO(r.content))
    if not set(REQUIRED).issubset(df.columns) or len(df) < 100:
        raise ValueError("Dataset validation failed.")
    for c in REQUIRED[-3:]:
        df[c] = pd.to_numeric(df[c], errors="raise")
        if not df[c].between(0,100).all():
            raise ValueError("Invalid score values.")
    return df
