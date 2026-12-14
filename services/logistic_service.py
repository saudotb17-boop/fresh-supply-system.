from fastapi import HTTPException
from sqlalchemy.orm import Session
from models.shipment import Shipment

VALID_STATUSES = {"pending", "in_transit", "delivered", "cancelled"}

def create_shipment(db: Session, payload):
    if db.query(Shipment).filter(Shipment.tracking_code == payload.tracking_code).first():
        raise HTTPException(status_code=409, detail="Tracking code already exists")
    if payload.min_temperature >= payload.max_temperature:
        raise HTTPException(status_code=400, detail="Minimum temperature must be below maximum")
    shipment = Shipment(**payload.model_dump())
    db.add(shipment); db.commit(); db.refresh(shipment)
    return shipment

def record_temperature(db: Session, shipment_id: int, temperature: float):
    shipment = db.query(Shipment).filter(Shipment.id == shipment_id).first()
    if not shipment:
        raise HTTPException(status_code=404, detail="Shipment not found")
    shipment.temperature = temperature
    if not shipment.min_temperature <= temperature <= shipment.max_temperature:
        shipment.status = "temperature_alert"
    db.commit(); db.refresh(shipment)
    return shipment

def update_status(db: Session, shipment_id: int, status: str):
    if status not in VALID_STATUSES:
        raise HTTPException(status_code=400, detail="Invalid shipment status")
    shipment = db.query(Shipment).filter(Shipment.id == shipment_id).first()
    if not shipment:
        raise HTTPException(status_code=404, detail="Shipment not found")
    shipment.status = status
    db.commit(); db.refresh(shipment)
    return shipment
