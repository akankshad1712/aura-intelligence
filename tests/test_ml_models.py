import numpy as np
import pandas as pd
import pytest

from app.ml import forecasting
from app.ml.anomaly import detect_anomalies


def make_sales_data(rows=40):
    return pd.DataFrame({
        "date": pd.date_range("2024-01-01", periods=rows),
        "sku": ["SKU-TEST"] * rows,
        "units_sold": [10 + (i % 7) for i in range(rows)],
        "inventory_on_hand": [100] * rows,
        "unit_price": [20.0] * rows,
        "supplier_lead_days": [5] * rows,
        "promotion": [0] * rows,
    })


class NegativeModel:
    def predict(self, features):
        return np.array([-5.0])


class PositiveModel:
    def predict(self, features):
        return np.array([12.0])


def test_training_rows_rejects_empty_data():
    with pytest.raises(ValueError, match="Not enough historical data"):
        forecasting._training_rows(make_sales_data(0))


def test_train_model_rejects_insufficient_rows():
    with pytest.raises(ValueError, match="At least 20 usable feature rows"):
        forecasting.train_model(make_sales_data(15))


def test_train_model_saves_model_and_metrics(tmp_path, monkeypatch):
    monkeypatch.setattr(forecasting.settings, "model_dir", str(tmp_path))

    metrics = forecasting.train_model(make_sales_data(40))

    assert metrics["holdout_rows"] > 0
    assert "mae" in metrics
    assert "rmse" in metrics
    assert "seasonal_naive_mae" in metrics
    assert (tmp_path / "demand_model.joblib").exists()
    assert (tmp_path / "metrics.json").exists()


def test_load_model_returns_none_when_missing(tmp_path, monkeypatch):
    monkeypatch.setattr(forecasting.settings, "model_dir", str(tmp_path))

    assert forecasting.load_model() is None


def test_load_model_loads_saved_model(tmp_path, monkeypatch):
    monkeypatch.setattr(forecasting.settings, "model_dir", str(tmp_path))

    forecasting.train_model(make_sales_data(40))
    model = forecasting.load_model()

    assert model is not None
    assert hasattr(model, "predict")


def test_forecast_empty_group_returns_zero():
    group = pd.DataFrame(columns=["date", "units_sold"])

    assert forecasting.forecast_sku(group, None) == 0.0


def test_forecast_short_history_uses_average():
    group = make_sales_data(3)

    result = forecasting.forecast_sku(group, None)

    assert result == pytest.approx(group["units_sold"].mean())


def test_forecast_without_model_uses_fallback():
    group = make_sales_data(10)

    result = forecasting.forecast_sku(group, None, horizon=3)

    assert result >= 0


def test_forecast_model_predictions_are_used():
    group = make_sales_data(10)

    result = forecasting.forecast_sku(group, PositiveModel(), horizon=3)

    assert result == pytest.approx(12.0)


def test_forecast_negative_predictions_are_clipped():
    group = make_sales_data(10)

    result = forecasting.forecast_sku(group, NegativeModel(), horizon=3)

    assert result == 0.0


def test_anomaly_detection_short_data_returns_zeros():
    df = make_sales_data(5)

    result = detect_anomalies(df)

    assert len(result) == 5
    assert result.sum() == 0
    assert result.index.equals(df.index)


def test_anomaly_detection_runs_for_sufficient_data():
    df = make_sales_data(30)

    result = detect_anomalies(df)

    assert len(result) == 30
    assert set(result.unique()).issubset({0, 1})
    assert result.index.equals(df.index)
