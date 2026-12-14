from pydantic import BaseModel, Field, ConfigDict

class ProductCreate(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    sku: str = Field(min_length=2, max_length=50)
    quantity: int = Field(default=0, ge=0)
    min_quantity: int = Field(default=5, ge=0)
    unit_price: float = Field(default=0, ge=0)
    category: str = "عام"

class ProductOut(ProductCreate):
    id: int
    model_config = ConfigDict(from_attributes=True)
