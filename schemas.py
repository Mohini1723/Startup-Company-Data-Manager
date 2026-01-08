from pydantic import BaseModel, Field, HttpUrl
from typing import List, Optional
from datetime import datetime

class ProductBase(BaseModel):
    name: str
    description: str
    target_audience: str
    key_features: str
    pricing_model: str

class ProductCreate(ProductBase):
    company_id: int

class Product(ProductBase):
    id: int
    company_id: int
    created_at: datetime
    class Config:
        from_attributes = True

class CompanyBase(BaseModel):
    name: str
    tagline: str = Field(..., max_length=100)
    description: str
    industry: str
    founded_year: int
    employee_count: int
    headquarters: str
    website_url: Optional[str] = None

class CompanyCreate(CompanyBase):
    pass

class Company(CompanyBase):
    id: int
    created_at: datetime
    class Config:
        from_attributes = True

class CompanyDetail(Company):
    products: List[Product] = []