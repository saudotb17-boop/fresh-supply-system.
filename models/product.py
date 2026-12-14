from sqlalchemy import Column, Integer, String, Float
from core.database import Base

class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(120), nullable=False, index=True)
    sku = Column(String(50), unique=True, nullable=False, index=True)
    quantity = Column(Integer, default=0, nullable=False)
    min_quantity = Column(Integer, default=5, nullable=False)
    unit_price = Column(Float, default=0.0, nullable=False)
    category = Column(String(80), default="عام")
