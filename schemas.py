from pydantic import BaseModel, HttpUrl
from typing import List, Optional

class GovSite(BaseModel):
    name: str
    url: str
    description: str

class SearchResponse(BaseModel):
    query: str
    results_count: int
    data: List[GovSite]