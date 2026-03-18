import requests


def generate_insights(kpis, detected_columns):

    prompt = f"""
You are a professional sales data analyst.

Here are the key metrics:
{kpis}

Detected columns:
{detected_columns}

Write clear business insights.

Include:
- Key findings
- Trends
- Simple recommendations
"""

    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3",
                "prompt": prompt,
                "stream": False
            }
        )

        return response.json()["response"]

    except:
        return "AI service not available"