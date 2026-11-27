import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest

def detect_anomalies(df: pd.DataFrame):
    features = df[["units_sold", "unit_price", "inventory_on_hand"]].astype(float).copy()
    if len(features) < 10:
        return pd.Series([0] * len(df), index=df.index)
    model = IsolationForest(contamination=0.05, random_state=42)
    labels = model.fit_predict(features)
    return pd.Series((labels == -1).astype(int), index=df.index)
