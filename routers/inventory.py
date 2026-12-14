from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from core.database import get_db
from schemas.product_schema import ProductCreate, ProductOut
from services.inventory_service import list_products, create_product, adjust_stock
router=APIRouter(prefix="/inventory",tags=["Inventory"])
@router.get("/",response_model=list[ProductOut])
def get_inventory(db:Session=Depends(get_db)): return list_products(db)
@router.post("/",response_model=ProductOut,status_code=201)
def add_product(data:ProductCreate,db:Session=Depends(get_db)): return create_product(db,data)
@router.post("/{product_id}/adjust",response_model=ProductOut)
def change_stock(product_id:int,amount:int,db:Session=Depends(get_db)): return adjust_stock(db,product_id,amount)
