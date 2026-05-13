import pandas as pd
from pathlib import Path

def load_metrics(filepath: str = "data/sample_metrics.csv") -> pd.DataFrame:
    """Load metrics CSV and validate structure."""
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"Metrics file not found: {filepath}")
    
    df = pd.read_csv(filepath, parse_dates=["date"])
    
    # Guarantee date column is always datetime — handle type consistently here
    df["date"] = pd.to_datetime(df["date"])
    
    required_cols = ["date", "daily_active_users", "revenue_usd", 
                     "conversion_rate", "session_duration_sec", "churn_rate"]
    
    missing = [c for c in required_cols if c not in df.columns]
    if missing:
        raise ValueError(f"Missing columns: {missing}")
    
    print(f"✅ Loaded {len(df)} rows from {filepath}")
    return df.sort_values("date").reset_index(drop=True)