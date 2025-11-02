from pydantic import BaseModel

class SEBIResponseModel(BaseModel):
    company_name: str
    date: str
    linkl: str