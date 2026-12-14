from fastapi import FastAPI
from core.database import Base, engine
from routers import inventory, shipments, auth

Base.metadata.create_all(bind=engine)
app = FastAPI(title="FreshSupply Core", version="1.0.0", description="Inventory, shipment and cold-chain tracking API")
app.include_router(auth.router)
app.include_router(inventory.router)
app.include_router(shipments.router)

@app.get("/", tags=["Health"])
def root():
    return {"project": "FreshSupply Core", "author": "سعود حمود صالح العتيبي", "status": "running"}

@app.get("/health", tags=["Health"])
def health():
    return {"status": "healthy"}
