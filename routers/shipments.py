from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from core.database import get_db
from models.shipment import Shipment
from schemas.shipment_schema import ShipmentCreate,ShipmentOut,TemperatureUpdate
from services.logistic_service import create_shipment,record_temperature,update_status
router=APIRouter(prefix="/shipments",tags=["Shipments"])
@router.get("/",response_model=list[ShipmentOut])
def list_shipments(db:Session=Depends(get_db)): return db.query(Shipment).order_by(Shipment.id.desc()).all()
@router.post("/",response_model=ShipmentOut,status_code=201)
def add_shipment(data:ShipmentCreate,db:Session=Depends(get_db)): return create_shipment(db,data)
@router.post("/{shipment_id}/temperature",response_model=ShipmentOut)
def add_temperature(shipment_id:int,data:TemperatureUpdate,db:Session=Depends(get_db)): return record_temperature(db,shipment_id,data.temperature)
@router.patch("/{shipment_id}/status",response_model=ShipmentOut)
def change_status(shipment_id:int,status:str,db:Session=Depends(get_db)): return update_status(db,shipment_id,status)
