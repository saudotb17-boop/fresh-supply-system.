# FreshSupply Core

نظام لإدارة المخزون والشحنات ومراقبة سلسلة التبريد، مبني باستخدام Python وFastAPI.

**إعداد الطالب: سعود حمود صالح العتيبي**

## Features
- Product inventory with unique SKU and stock adjustment.
- Shipment creation and tracking status.
- Cold-chain temperature recording with out-of-range alerts.
- User registration and password verification.
- Interactive API documentation.

## Project structure
```
core/       # Database and configuration
models/     # SQLAlchemy models
routers/    # API endpoints
schemas/    # Request and response validation
services/   # Business logic
tests/      # Automated tests
docs/       # SRS and diagrams
main.py
requirements.txt
```

## Run locally
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```
Open http://127.0.0.1:8000/docs for Swagger UI.

## Main endpoints
- GET/POST /inventory/
- POST /inventory/{product_id}/adjust?amount=5
- GET/POST /shipments/
- POST /shipments/{shipment_id}/temperature
- PATCH /shipments/{shipment_id}/status?status=in_transit
- POST /auth/register and POST /auth/login

## Configuration
Set DATABASE_URL to use another SQLAlchemy database URL. Set APP_SECRET to a long random secret before deployment.

## Author
سعود حمود صالح العتيبي
