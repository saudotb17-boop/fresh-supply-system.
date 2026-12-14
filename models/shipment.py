from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from sqlalchemy.sql import func
from core.database import Base

class Shipment(Base):
    __tablename__ = "shipments"
    id = Column(Integer, primary_key=True, index=True)
    tracking_code = Column(String(40), unique=True, nullable=False, index=True)
    destination = Column(String(180), nullable=False)
    status = Column(String(30), default="pending", nullable=False)
    temperature = Column(Float, nullable=True)
    min_temperature = Column(Float, default=2.0)
    max_temperature = Column(Float, default=8.0)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
