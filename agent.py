from src.data_loader import load_metrics
from src.anomaly_detector import detect_anomalies
from src.insight_generator import generate_insights
from datetime import datetime

def run_agent():
    print("=" * 60)
    print("📊 METRICS MONITORING AGENT")
    print(f"🕐 Running: {datetime.today().strftime('%Y-%m-%d %H:%M')}")
    print("=" * 60)

    # Step 1: Load data
    print("\n📥 Loading metrics...")
    df = load_metrics()

    # Step 2: Detect anomalies
    print("\n🔍 Detecting anomalies...")
    anomalies = detect_anomalies(df)
    
    if anomalies:
        print(f"\n⚠️  {len(anomalies)} anomaly(s) detected:")
        for a in anomalies:
            print(f"   • {a['metric']}: {a['value']} "
                  f"({a['pct_change']}% {a['direction']} normal, "
                  f"Z-score: {a['z_score']})")
    else:
        print("\n✅ No anomalies detected today.")

    # Step 3: Generate narrative with Claude
    print("\n🤖 Generating insights with Claude...")
    today = df.iloc[-1]["date"].strftime("%Y-%m-%d")
    insight = generate_insights(anomalies, today)
    
    print("\n" + "=" * 60)
    print("📝 INSIGHT REPORT")
    print("=" * 60)
    print(insight)
    print("=" * 60)

if __name__ == "__main__":
    run_agent()