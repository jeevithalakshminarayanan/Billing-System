from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from typing import List
from app.db.database import get_db
from app.models import models
from app.schemas import schemas
from app.services import email_service
from app.utils.denomination import calculate_denominations

router = APIRouter()
# Endpoint to create a new bill
@router.post("/", response_model=schemas.Bill)
async def create_bill(
    bill: schemas.BillCreate,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):
    # Calculate total and create bill
    total_amount = 0
    db_bill = models.Bill(
        customer_email=bill.customer_email,
        paid_amount=bill.paid_amount,
        total_amount=total_amount
    )
    db.add(db_bill)
    db.commit()
    
    # Add bill items
    for item in bill.items:
        product = db.query(models.Product).filter(models.Product.id == item.product_id).first()
        if not product:
            db.rollback()
            raise HTTPException(status_code=404, detail=f"Product {item.product_id} not found")
        
        if product.available_stock < item.quantity:
            db.rollback()
            raise HTTPException(
                status_code=400,
                detail=f"Insufficient stock for product {product.product_id}"
            )
        
        total_price = product.price * item.quantity
        db_item = models.BillItem(
            bill_id=db_bill.id,
            product_id=item.product_id,
            quantity=item.quantity,
            unit_price=product.price,
            total_price=total_price
        )
        total_amount += total_price
        
        # Update stock
        product.available_stock -= item.quantity
        db.add(db_item)
    
    db_bill.total_amount = total_amount
    db.commit()
    db.refresh(db_bill)
    
    # Calculate change denominations
    change = bill.paid_amount - total_amount
    if change < 0:
        raise HTTPException(status_code=400, detail="Insufficient payment")
    
    denominations = calculate_denominations(change, db)
    
    # Send invoice in background
    background_tasks.add_task(
        email_service.send_invoice,
        customer_email=bill.customer_email,
        bill=db_bill,
        denominations=denominations
    )
    
    return db_bill

@router.get("/", response_model=List[schemas.Bill])
def get_bills(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    bills = db.query(models.Bill).offset(skip).limit(limit).all()
    return bills

@router.get("/{bill_id}", response_model=schemas.Bill)
def get_bill(bill_id: int, db: Session = Depends(get_db)):
    bill = db.query(models.Bill).filter(models.Bill.id == bill_id).first()
    if not bill:
        raise HTTPException(status_code=404, detail="Bill not found")
    return bill

