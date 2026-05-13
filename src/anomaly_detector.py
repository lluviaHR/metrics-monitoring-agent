import pandas as pd
import numpy as np
from scipy import stats

def detect_anomalies(df: pd.DataFrame, z_threshold: float = 2.5) -> list[dict]:
    """
    Detect anomalies in the most recent day's metrics
    using Z-score against the historical baseline.
    """
    metrics = [
        "daily_active_users",
        "revenue_usd", 
        "conversion_rate",
        "session_duration_sec",
        "churn_rate"
    ]
    
    # Use all data except the last row as baseline
    baseline = df.iloc[:-1]
    latest = df.iloc[-1]
    
    anomalies = []
    
    for metric in metrics:
        mean = baseline[metric].mean()
        std = baseline[metric].std()
        value = latest[metric]
        
        if std == 0:
            continue
            
        z_score = (value - mean) / std
        
        if abs(z_score) >= z_threshold:
            direction = "above" if z_score > 0 else "below"
            pct_change = ((value - mean) / mean) * 100
            
            anomalies.append({
                "metric": metric,
                "value": round(value, 4),
                "mean": round(mean, 4),
                "z_score": round(z_score, 2),
                "direction": direction,
                "pct_change": round(pct_change, 1)
            })
    
    return anomalies