import pandas as pd
from src.analytics import quality,outliers

def test_quality():
    assert quality(pd.DataFrame({"score":[1,2,3]})).loc[0,"Missing"] == 0

def test_outliers():
    d=pd.DataFrame({"math score":[1,2,3,4,5],
      "reading score":[1,2,3,4,5],"writing score":[1,2,3,4,5]})
    assert len(outliers(d)) == 3
