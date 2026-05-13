# Metrics Monitoring Agent

An AI-powered business metrics monitoring agent that automatically detects anomalies in daily KPIs and generates plain-language insight reports using Claude AI.

## What it does

1. **Loads** daily business metrics from a data source
2. **Detects** anomalies using Z-score statistical analysis
3. **Generates** a plain-language business narrative using the Claude API
4. **Delivers** actionable recommendations for business stakeholders

## Why it matters

Business teams spend hours manually reviewing dashboards to spot problems. This agent automates that process — running in seconds and delivering a clear, human-readable summary of what's wrong and what to do next.

## Sample Output
📊 METRICS MONITORING AGENT
🕐 Running: 2026-05-13 13:46
📥 Loading metrics...
✅ Loaded 90 rows from data/sample_metrics.csv
🔍 Detecting anomalies...
⚠️  2 anomaly(s) detected:
• daily_active_users: 28000 (-43.6% below normal, Z-score: -7.71)
• churn_rate: 0.045 (196.9% above normal, Z-score: 14.09)
🤖 Generating insights with Claude...
📝 INSIGHT REPORT
Today we saw a significant drop in active users (28,000 vs.
our typical ~50,000) alongside a sharp spike in customer
churn — nearly triple our normal rate. This combination
suggests a serious user retention issue, potentially from
a service disruption or product problem. Immediately
investigate whether there was a platform outage or recent
product change, and pull customer feedback from the past
24-48 hours to identify the root cause.

## Tech Stack

- **Python 3.11+**
- **Claude API** (Anthropic) — AI-powered insight generation
- **pandas** — data loading and manipulation
- **numpy / scipy** — statistical anomaly detection
- **python-dotenv** — secure API key management

## Project Structure
metrics-monitoring-agent/
├── data/
│   └── sample_metrics.csv      # synthetic business metrics
├── src/
│   ├── data_loader.py          # loads and validates data
│   ├── anomaly_detector.py     # Z-score anomaly detection
│   └── insight_generator.py   # Claude API integration
├── agent.py                    # main orchestrator
├── generate_data.py            # synthetic data generator
├── requirements.txt            # dependencies
└── README.md
## Setup

1. Clone the repo
```bash
git clone https://github.com/lluviaHR/metrics-monitoring-agent.git
cd metrics-monitoring-agent
```

2. Install dependencies
```bash
pip install -r requirements.txt
```

3. Add your Anthropic API key
```bash
cp .env.example .env
# edit .env and add your ANTHROPIC_API_KEY
```

4. Generate sample data
```bash
python generate_data.py
```

5. Run the agent
```bash
python agent.py
```

## Author

Lluvia Hernandez — [LinkedIn](https://www.linkedin.com/in/lluviahernandez) | [GitHub](https://github.com/lluviaHR)