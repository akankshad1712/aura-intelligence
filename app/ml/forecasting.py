from pathlib import Path
import json
import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error
from app.core.config import settings
from app.ml.features import feature_frame

FEATURES = ["dayofweek", "month", "dayofyear", "lag_1", "lag_7", "rolling_mean_7", "rolling_std_7", "promotion"]

def _training_rows(df):
    parts = []
    for _, group in df.groupby("sku"):
        f = feature_frame(group)
        parts.append(f.dropna(subset=FEATURES + ["units_sold"]))
    if not parts:
        raise ValueError("Not enough historical data to create lag features.")
    return pd.concat(parts, ignore_index=True)

def train_model(df):
    rows = _training_rows(df)
    rows = rows.sort_values("date")
    if len(rows) < 20:
        raise ValueError("At least 20 usable feature rows are required.")
    split = max(int(len(rows) * 0.8), 1)
    train, test = rows.iloc[:split], rows.iloc[split:]
    if test.empty:
        raise ValueError("Not enough rows for chronological holdout evaluation.")
    model = RandomForestRegressor(n_estimators=160, max_depth=12, min_samples_leaf=2, random_state=42, n_jobs=-1)
    model.fit(train[FEATURES], train["units_sold"])
    pred = np.maximum(model.predict(test[FEATURES]), 0)
    baseline = np.maximum(test["lag_7"].to_numpy(), 0)
    metrics = {
        "holdout_rows": int(len(test)),
        "mae": round(float(mean_absolute_error(test["units_sold"], pred)), 3),
        "rmse": round(float(mean_squared_error(test["units_sold"], pred) ** 0.5), 3),
        "seasonal_naive_mae": round(float(mean_absolute_error(test["units_sold"], baseline)), 3),
        "evaluation": "chronological holdout; aggregate across SKUs"
    }
    Path(settings.model_dir).mkdir(parents=True, exist_ok=True)
    joblib.dump(model, Path(settings.model_dir) / "demand_model.joblib")
    (Path(settings.model_dir) / "metrics.json").write_text(json.dumps(metrics, indent=2))
    return metrics

def load_model():
    path = Path(settings.model_dir) / "demand_model.joblib"
    return joblib.load(path) if path.exists() else None

def forecast_sku(group: pd.DataFrame, model, horizon=7):
    g = group.sort_values("date").copy()
    if len(g) < 8:
        return float(g["units_sold"].tail(7).mean()) if len(g) else 0.0
    history = list(g["units_sold"].astype(float))
    last_date = pd.to_datetime(g["date"].max())
    last_promo = int(g["promotion"].iloc[-1]) if "promotion" in g else 0
    preds = []
    for step in range(1, horizon + 1):
        date = last_date + pd.Timedelta(days=step)
        lag1 = history[-1]
        lag7 = history[-7] if len(history) >= 7 else float(np.mean(history))
        window = history[-7:]
        x = pd.DataFrame([{
            "dayofweek": date.dayofweek, "month": date.month, "dayofyear": date.dayofyear,
            "lag_1": lag1, "lag_7": lag7, "rolling_mean_7": float(np.mean(window)),
            "rolling_std_7": float(np.std(window, ddof=1)) if len(window) > 1 else 0.0,
            "promotion": last_promo
        }], columns=FEATURES)
        value = max(float(model.predict(x)[0]), 0.0) if model is not None else max(float(np.mean(window)), 0.0)
        preds.append(value)
        history.append(value)
    return float(np.mean(preds))
