import json
import os
from typing import List
from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import func

import models, schemas, database
from database import engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Startup Company Data Manager")

@app.get("/")
def read_root():
    return {"message": "Welcome to the Startup Data API. Visit /docs for documentation."}


@app.post("/load-data", tags=["Data Management"])
def load_data_from_json(db: Session = Depends(get_db)):
    if not os.path.exists("startup_data.json"):
        raise HTTPException(status_code=404, detail="startup_data.json not found. Run generate_data.py first.")
    
    with open("startup_data.json", "r") as f:
        data = json.load(f)
    
    companies_loaded = 0
    for co_data in data.get("companies", []):
        exists = db.query(models.Company).filter(models.Company.name == co_data["name"]).first()
        if exists:
            continue
            
        db_company = models.Company(
            name=co_data["name"],
            tagline=co_data["tagline"],
            description=co_data["description"],
            industry=co_data["industry"],
            founded_year=co_data.get("founded_year"),
            employee_count=co_data.get("employee_count"),
            headquarters=co_data["headquarters"],
            website_url=co_data.get("website_url")
        )
        db.add(db_company)
        db.flush() 
        
        for prod_data in co_data.get("products", []):
            db_product = models.Product(
                **prod_data,
                company_id=db_company.id
            )
            db.add(db_product)
        
        companies_loaded += 1
    
    db.commit()
    return {"message": f"Successfully loaded {companies_loaded} new companies."}


@app.get("/companies", response_model=List[schemas.Company], tags=["Companies"])
def list_companies(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return db.query(models.Company).offset(skip).limit(limit).all()

@app.get("/companies/{id}", response_model=schemas.CompanyDetail, tags=["Companies"])
def get_company(id: int, db: Session = Depends(get_db)):
    company = db.query(models.Company).filter(models.Company.id == id).first()
    if not company:
        raise HTTPException(status_code=404, detail="Company not found")
    return company

@app.post("/companies", response_model=schemas.Company, tags=["Companies"])
def create_company(company: schemas.CompanyCreate, db: Session = Depends(get_db)):
    db_company = models.Company(**company.dict())
    db.add(db_company)
    db.commit()
    db.refresh(db_company)
    return db_company

@app.put("/companies/{id}", response_model=schemas.Company, tags=["Companies"])
def update_company(id: int, company_update: schemas.CompanyCreate, db: Session = Depends(get_db)):
    db_company = db.query(models.Company).filter(models.Company.id == id).first()
    if not db_company:
        raise HTTPException(status_code=404, detail="Company not found")
    
    for key, value in company_update.dict().items():
        setattr(db_company, key, value)
    
    db.commit()
    db.refresh(db_company)
    return db_company

@app.delete("/companies/{id}", tags=["Companies"])
def delete_company(id: int, db: Session = Depends(get_db)):
    db_company = db.query(models.Company).filter(models.Company.id == id).first()
    if not db_company:
        raise HTTPException(status_code=404, detail="Company not found")
    db.delete(db_company)
    db.commit()
    return {"message": "Company and its products deleted"}


@app.get("/products", response_model=List[schemas.Product], tags=["Products"])
def list_products(db: Session = Depends(get_db)):
    return db.query(models.Product).all()

@app.post("/products", response_model=schemas.Product, tags=["Products"])
def create_product(product: schemas.ProductCreate, db: Session = Depends(get_db)):
    db_product = models.Product(**product.dict())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

@app.get("/products/{id}", response_model=schemas.Product, tags=["Products"])
def get_product(id: int, db: Session = Depends(get_db)):
    product = db.query(models.Product).filter(models.Product.id == id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@app.put("/products/{id}", response_model=schemas.Product, tags=["Products"])
def update_product(id: int, product_update: schemas.ProductCreate, db: Session = Depends(get_db)):
    db_product = db.query(models.Product).filter(models.Product.id == id).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    for key, value in product_update.dict().items():
        setattr(db_product, key, value)
    
    db.commit()
    db.refresh(db_product)
    return db_product

@app.delete("/products/{id}", tags=["Products"])
def delete_product(id: int, db: Session = Depends(get_db)):
    db_product = db.query(models.Product).filter(models.Product.id == id).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")
    db.delete(db_product)
    db.commit()
    return {"message": "Product deleted"}