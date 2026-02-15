from services.web_search_service import search_company_web
from services.llm_service import structure_company_data


def get_company_profile(company_input: str):
    raw_data = search_company_web(company_input)
    structured_data = structure_company_data(raw_data)
    return structured_data
