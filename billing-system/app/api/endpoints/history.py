from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.db.database import get_db
from app.models import models
from app.schemas import schemas

router = APIRouter()

@router.get("/customer/{email}", response_model=List[schemas.Bill])
def get_customer_bills(email: str, db: Session = Depends(get_db)):
    bills = db.query(models.Bill).filter(models.Bill.customer_email == email).all()
    return bills

@router.get("/bill/{bill_id}/items", response_model=List[schemas.BillItem])
def get_bill_items(bill_id: int, db: Session = Depends(get_db)):
    bill = db.query(models.Bill).filter(models.Bill.id == bill_id).first()
    if not bill:
        raise HTTPException(status_code=404, detail="Bill not found")
    return bill.items