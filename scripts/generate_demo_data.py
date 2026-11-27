from pathlib import Path
import numpy as np
import pandas as pd

rng = np.random.default_rng(17)
rows = []
dates = pd.date_range("2024-01-01", periods=180, freq="D")
products = [
    ("SKU-1001", "Beverages", 32, 95, 5.5, 5),
    ("SKU-1002", "Electronics", 8, 38, 24.0, 12),
    ("SKU-1003", "Home", 14, 55, 18.0, 8),
    ("SKU-1004", "Personal Care", 24, 80, 7.0, 6),
    ("SKU-1005", "Grocery", 42, 130, 3.0, 4),
    ("SKU-1006", "Sports", 11, 44, 29.0, 10),
]
for sku, category, base, stock, price, lead in products:
    inventory = stock
    for i, date in enumerate(dates):
        weekly = 1.0 + 0.18 * np.sin(2 * np.pi * date.dayofweek / 7)
        season = 1.0 + 0.12 * np.sin(2 * np.pi * i / 60)
        promotion = int(rng.random() < 0.08)
        demand = max(0, int(rng.normal(base * weekly * season * (1.45 if promotion else 1), max(1, base * .13))))
        inventory = max(0, inventory - demand + (base * 7 if i % 7 == 0 else 0))
        # Occasional artificial spike for anomaly-detection pipeline validation.
        if i in (67, 129) and sku in ("SKU-1002", "SKU-1005"):
            demand *= 3
        rows.append([date.date().isoformat(), sku, demand, inventory, price, lead, promotion, category])
out = Path(__file__).resolve().parents[1] / "data" / "demo_sales_inventory.csv"
out.parent.mkdir(parents=True, exist_ok=True)
pd.DataFrame(rows, columns=["date","sku","units_sold","inventory_on_hand","unit_price","supplier_lead_days","promotion","category"]).to_csv(out, index=False)
print(f"Wrote {len(rows)} demo rows to {out}")
