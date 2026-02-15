from pydantic import BaseModel
from typing import List, Optional


class Executive(BaseModel):
    name: str
    title: str


class CompanyProfile(BaseModel):
    company_name: str
    summary: str
    public_or_private: str
    ticker: Optional[str]
    market_cap: Optional[str]
    revenue: Optional[str]
    ebitda: Optional[str]
    executives: List[Executive]
    parent_company: Optional[str]
    subsidiaries: List[str]
    recent_announcements: List[str]
