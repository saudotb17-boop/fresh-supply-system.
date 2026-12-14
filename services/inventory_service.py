from sqlalchemy.orm import Session
from fastapi import HTTPException
from models.product import Product
from schemas.product_schema import ProductCreate

def list_products(db: Session):
    return db.query(Product).order_by(Product.id.desc()).all()

def create_product(db: Session, data: ProductCreate):
    if db.query(Product).filter(Product.sku == data.sku).first():
        raise HTTPException(status_code=409, detail="SKU already exists")
    item = Product(**data.model_dump())
    db.add(item); db.commit(); db.refresh(item)
    return item

def adjust_stock(db: Session, product_id: int, amount: int):
    item = db.query(Product).filter(Product.id == product_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Product not found")
    if item.quantity + amount < 0:
        raise HTTPException(status_code=400, detail="Insufficient stock")
    item.quantity += amount
    db.commit(); db.refresh(item)
    return item
