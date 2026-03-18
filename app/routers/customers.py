from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app import models, schemas
from fastapi_pagination import Page
from fastapi_pagination.ext.sqlalchemy import paginate

router = APIRouter()

@router.get("/customers", response_model=Page[schemas.Customer])
def get_customers(name: str | None = Query(None), db: Session = Depends(get_db)):
    query = db.query(models.Customer)
    if name:
        query = query.filter(models.Customer.name.ilike(f"%{name}%"))

    return paginate(query)

@router.post("/customers", response_model=schemas.Customer)
def create_customer(customer: schemas.CreateCustomer, db: Session = Depends(get_db)):
    db_customer = models.Customer(
        name=customer.name, 
        email=customer.email
    )
    
    db.add(db_customer)
    db.commit()
    db.refresh(db_customer)
    return db_customer