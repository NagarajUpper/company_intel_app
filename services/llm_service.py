from openai import OpenAI
import os
from dotenv import load_dotenv
load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def structure_company_data(raw_text: str) -> dict:
    import re
    import json
    prompt = f"""
    Convert the following company information into structured JSON.

    Fields:
    company_name
    summary
    public_or_private
    ticker
    market_cap
    revenue
    ebitda
    executives (name, title)
    parent_company
    subsidiaries
    recent_announcements

    Text:
    {raw_text}
    """

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        temperature=0,
        messages=[{"role": "user", "content": prompt}],
    )

    content = response.choices[0].message.content
    if isinstance(content, dict):
        return content

    # Extract JSON from code block or surrounding text
    json_match = re.search(r"\{[\s\S]*\}", content)
    if json_match:
        json_str = json_match.group(0)
    else:
        json_str = content

    try:
        return json.loads(json_str)
    except Exception:
        # Try to fix common JSON issues (single quotes, trailing commas, etc.)
        fixed = json_str.replace("'", '"')
        try:
            return json.loads(fixed)
        except Exception:
            return {"raw": content}
