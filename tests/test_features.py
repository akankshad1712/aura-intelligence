import pandas as pd
from app.ml.features import prepare_frame, feature_frame

def test_feature_generation():
    df = pd.DataFrame({
        "date": pd.date_range("2024-01-01", periods=12),
        "sku": ["A"]*12, "units_sold": list(range(1,13)),
        "inventory_on_hand": [50]*12, "unit_price": [10]*12,
        "supplier_lead_days": [5]*12
    })
    out = prepare_frame(df)
    features = feature_frame(out)
    assert "lag_7" in features
    assert features["lag_7"].iloc[7] == 1

def test_missing_columns_rejected():
    try:
        prepare_frame(pd.DataFrame({"sku":["A"]}))
        assert False
    except ValueError as e:
        assert "Missing required columns" in str(e)
