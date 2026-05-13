import anthropic
import os
from dotenv import load_dotenv

load_dotenv()

def generate_insights(anomalies: list[dict], date: str) -> str:
    """Send anomalies to Claude and get a plain-language business narrative."""
    
    if not anomalies:
        return "✅ No anomalies detected today. All metrics are within normal range."
    
    client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
    
    anomaly_text = "\n".join([
        f"- {a['metric']}: {a['value']} (normal avg: {a['mean']}, "
        f"Z-score: {a['z_score']}, {a['pct_change']}% {a['direction']} normal)"
        for a in anomalies
    ])
    
    prompt = f"""You are a senior data analyst preparing a daily metrics briefing for business leadership.

Date: {date}

The following metrics have been flagged as anomalies today:
{anomaly_text}

Write a concise, plain-language insight report (3-4 sentences) that:
1. Summarizes what happened today
2. Highlights the business risk or opportunity
3. Suggests a next step or investigation

Be direct and business-focused. No technical jargon."""

    message = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=300,
        messages=[{"role": "user", "content": prompt}]
    )
    
    return message.content[0].text