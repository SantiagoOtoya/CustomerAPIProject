from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app import models, schemas
from app.database import get_db

router = APIRouter()

@router.get("/customers/{customer_id}/purchases", response_model=list[schemas.Purchase])
def get_purchases(customer_id: int, db: Session = Depends(get_db)):
    return db.query(models.Purchase).filter(models.Purchase.customer_id == customer_id).all()

@router.post("/purchases")
def create_purchase(purchase: schemas.CreatePurchase, db: Session = Depends(get_db)):
    db_purchase = models.Purchase(
        customer_id=purchase.customer_id,
        product_name=purchase.product_name,
        amount=purchase.amount
    )
    
    db.add(db_purchase)
    db.commit()
    db.refresh(db_purchase)
    return db_purchase
    
