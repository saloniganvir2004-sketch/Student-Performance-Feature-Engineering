import pandas as pd
import numpy as np
from scipy.stats import zscore

def quality(df):
    return pd.DataFrame({
        "Feature":df.columns,
        "Type":[str(df[c].dtype) for c in df],
        "Missing":[df[c].isna().sum() for c in df],
        "Missing %":[round(df[c].isna().mean()*100,2) for c in df],
        "Unique":[df[c].nunique() for c in df]
    })

def outliers(df):
    rows=[]
    for c in ["math score","reading score","writing score"]:
        x=df[c].dropna()
        q1,q3=x.quantile([.25,.75])
        iqr=q3-q1
        rows.append({"Feature":c,
          "IQR flags":int(((x<q1-1.5*iqr)|(x>q3+1.5*iqr)).sum()),
          "Z-score flags":int((np.abs(zscore(x))>3).sum())})
    return pd.DataFrame(rows)
