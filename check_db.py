
import os
import sys

# Force the correct working directory
project_root = "/home/mohini/Desktop/wedecode.io"
os.chdir(project_root)
sys.path.append(project_root)

from sqlalchemy.orm import Session

from database import SessionLocal, engine
import models

# Create a session
db = SessionLocal()

# Query all companies
companies = db.query(models.Company).all()

print(f"Total companies in DB: {len(companies)}")
print("-" * 30)
for company in companies:
    product_count = len(company.products)
    print(f"ID: {company.id} | Name: {company.name} | Products: {product_count}")
