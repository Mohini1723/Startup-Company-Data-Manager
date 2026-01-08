from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from database import Base
import datetime

class Company(Base):
    __tablename__ = "companies"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    tagline = Column(String(100))
    description = Column(Text)
    industry = Column(String)
    founded_year = Column(Integer)
    employee_count = Column(Integer)
    headquarters = Column(String)
    website_url = Column(String)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    
    products = relationship("Product", back_populates="owner", cascade="all, delete-orphan")

class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True, index=True)
    company_id = Column(Integer, ForeignKey("companies.id"))
    name = Column(String)
    description = Column(Text)
    target_audience = Column(String)
    key_features = Column(Text)
    pricing_model = Column(String)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    owner = relationship("Company", back_populates="products")