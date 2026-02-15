from openai import OpenAI
import os
from dotenv import load_dotenv
load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def search_company_web(company_query: str) -> str:
    prompt = f"""
    Search the web and gather detailed factual information about the company: {company_query}.
    Include:
    - Overview
    - Ownership (public/private)
    - Financials
    - Leadership
    - Parent/subsidiaries
    - Recent news
    - Stock ticker and market cap if public.
    """

    response = client.responses.create(
        model="gpt-4.1",
        tools=[{"type": "web_search"}],
        input=prompt
    )

    return response.output_text
