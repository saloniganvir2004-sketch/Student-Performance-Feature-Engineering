import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder,StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.model_selection import KFold,cross_validate
from sklearn.ensemble import RandomForestRegressor,ExtraTreesRegressor,HistGradientBoostingRegressor
from sklearn.linear_model import Ridge

def benchmark(df,target,exclude=True):
    cols=["parental level of education","lunch","test preparation course"]
    if not exclude:
        cols += ["gender","race/ethnicity"]
    X,y=df[cols],df[target]
    cats=X.select_dtypes(include="object").columns.tolist()
    nums=X.select_dtypes(include=np.number).columns.tolist()
    prep=ColumnTransformer([
      ("num",Pipeline([("impute",SimpleImputer(strategy="median")),
                       ("scale",StandardScaler())]),nums),
      ("cat",Pipeline([("impute",SimpleImputer(strategy="most_frequent")),
                       ("encode",OneHotEncoder(handle_unknown="ignore"))]),cats)])
    models={
      "Ridge":Ridge(alpha=2),
      "Random Forest":RandomForestRegressor(n_estimators=150,min_samples_leaf=3,random_state=42,n_jobs=-1),
      "Extra Trees":ExtraTreesRegressor(n_estimators=150,min_samples_leaf=3,random_state=42,n_jobs=-1),
      "Gradient Boosting":HistGradientBoostingRegressor(max_iter=100,random_state=42)}
    cv=KFold(n_splits=5,shuffle=True,random_state=42)
    rows=[]
    for name,model in models.items():
        pipe=Pipeline([("prep",prep),("model",model)])
        scores=cross_validate(pipe,X,y,cv=cv,
             scoring={"mae":"neg_mean_absolute_error","r2":"r2"})
        rows.append({"Model":name,"MAE":-scores["test_mae"].mean(),
                     "R2":scores["test_r2"].mean(),
                     "MAE SD":scores["test_mae"].std()})
    return pd.DataFrame(rows).sort_values("MAE").round(3)
