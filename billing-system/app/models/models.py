from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from app.db.database import Base

class Product(Base):
    __tablename__ = "products"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    product_id = Column(String, unique=True, index=True)
    available_stock = Column(Integer)
    price = Column(Float)
    
    bill_items = relationship("BillItem", back_populates="product")

class Bill(Base):
    __tablename__ = "bills"
    
    id = Column(Integer, primary_key=True, index=True)
    customer_email = Column(String, index=True)
    total_amount = Column(Float)
    paid_amount = Column(Float)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    items = relationship("BillItem", back_populates="bill")

class BillItem(Base):
    __tablename__ = "bill_items"
    
    id = Column(Integer, primary_key=True, index=True)
    bill_id = Column(Integer, ForeignKey("bills.id"))
    product_id = Column(Integer, ForeignKey("products.id"))
    quantity = Column(Integer)
    unit_price = Column(Float)
    total_price = Column(Float)
    
    bill = relationship("Bill", back_populates="items")
    product = relationship("Product", back_populates="bill_items")

class Denomination(Base):
    __tablename__ = "denominations"
    
    id = Column(Integer, primary_key=True, index=True)
    value = Column(Float)
    count = Column(Integer)