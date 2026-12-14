from pydantic import BaseModel, Field, ConfigDict
from typing import Optional

class ShipmentCreate(BaseModel):
    tracking_code: str = Field(min_length=3, max_length=40)
    destination: str = Field(min_length=2, max_length=180)
    product_id: Optional[int] = None
    min_temperature: float = 2
    max_temperature: float = 8

class TemperatureUpdate(BaseModel):
    temperature: float

class ShipmentOut(BaseModel):
    id: int
    tracking_code: str
    destination: str
    status: str
    temperature: Optional[float]
    min_temperature: float
    max_temperature: float
    model_config = ConfigDict(from_attributes=True)
