import pandas as pd

REQUIRED = {"date", "sku", "units_sold", "inventory_on_hand", "unit_price", "supplier_lead_days"}

def prepare_frame(df: pd.DataFrame) -> pd.DataFrame:
    missing = REQUIRED - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(sorted(missing))}")
    out = df.copy()
    out["date"] = pd.to_datetime(out["date"], errors="coerce")
    numeric = ["units_sold", "inventory_on_hand", "unit_price", "supplier_lead_days"]
    for col in numeric:
        out[col] = pd.to_numeric(out[col], errors="coerce")
    if "promotion" not in out:
        out["promotion"] = 0
    out["promotion"] = pd.to_numeric(out["promotion"], errors="coerce").fillna(0).clip(0, 1).astype(int)
    if "category" not in out:
        out["category"] = "Uncategorized"
    out["category"] = out["category"].fillna("Uncategorized").astype(str)
    return out

def feature_frame(group: pd.DataFrame) -> pd.DataFrame:
    g = group.copy()
    g["date"] = pd.to_datetime(g["date"], errors="coerce")
    g = g.sort_values("date")
    g["dayofweek"] = g["date"].dt.dayofweek
    g["month"] = g["date"].dt.month
    g["dayofyear"] = g["date"].dt.dayofyear
    g["lag_1"] = g["units_sold"].shift(1)
    g["lag_7"] = g["units_sold"].shift(7)
    g["rolling_mean_7"] = g["units_sold"].shift(1).rolling(7, min_periods=2).mean()
    g["rolling_std_7"] = g["units_sold"].shift(1).rolling(7, min_periods=2).std()
    return g
