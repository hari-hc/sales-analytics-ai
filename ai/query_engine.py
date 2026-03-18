import requests


def generate_code(question, columns):

    prompt = f"""
You are a Python data analyst.

Dataset columns:
{columns}

User question:
{question}

IMPORTANT RULES:
- Use ONLY pandas
- Use dataframe name: df
- Return ONLY a SINGLE LINE of code
- Do NOT use import
- Do NOT use matplotlib or seaborn
- Do NOT use multiple lines
- Do NOT include ``` or explanations
- Use ONLY columns that exist in dataset
- When selecting multiple columns, ALWAYS use:
  df[['col1', 'col2']]
- If column contains months like Jan, Feb, treat them as categorical
- Prefer simple groupby operations

Example:
df.groupby('Region')['Sales'].sum()
df.groupby('Region')[['Sales', 'Profit']].sum()

Now generate code:
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3",
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]


def execute_code(code, df):

    try:
        # 🔥 Clean AI output
        code = code.replace("```python", "").replace("```", "").strip()

        # 🔥 Fix common pandas mistake (single bracket → double)
       

        # 🔥 Block dangerous code
        forbidden = ["import", "os", "sys", "open", "eval", "exec"]
        if any(word in code.lower() for word in forbidden):
            return "Unsafe code detected"

        local_vars = {"df": df}

        exec(f"result = {code}", {}, local_vars)

        result = local_vars.get("result", None)

        # 🔥 Handle empty results
        if result is None:
            return "No result returned"

        if hasattr(result, "empty") and result.empty:
            return "No data available for this query"

        return result

    except Exception as e:
        return f"AI Error handled: {str(e)}"