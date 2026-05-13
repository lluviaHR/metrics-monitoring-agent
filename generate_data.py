import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

np.random.seed(42)

# Generate 90 days of daily business metrics
days = 90
dates = [datetime.today() - timedelta(days=i) for i in range(days, 0, -1)]

df = pd.DataFrame({
    "date": dates,
    "daily_active_users": np.random.normal(50000, 3000, days).astype(int),
    "revenue_usd": np.random.normal(120000, 8000, days).round(2),
    "conversion_rate": np.random.normal(0.032, 0.003, days).round(4),
    "session_duration_sec": np.random.normal(180, 20, days).round(1),
    "churn_rate": np.random.normal(0.015, 0.002, days).round(4),
})

# Inject anomalies into historical data (for realism)
df.loc[30, "revenue_usd"] = 195000        # historical revenue spike
df.loc[60, "conversion_rate"] = 0.018     # historical conversion drop

# Inject anomalies into the LAST row (today) so detector finds them
df.loc[89, "daily_active_users"] = 28000  # today: big DAU drop
df.loc[89, "churn_rate"] = 0.045          # today: churn spike

df["date"] = df["date"].dt.strftime("%Y-%m-%d")

os.makedirs("data", exist_ok=True)
df.to_csv("data/sample_metrics.csv", index=False)
print("✅ sample_metrics.csv created with", len(df), "rows")
print("\nToday's metrics (last row):")
print(df.tail(1).to_string(index=False))