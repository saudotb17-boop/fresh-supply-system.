# FreshSupply Core — SRS
**Student:** سعود حمود صالح العتيبي

## Purpose
API system for inventory, shipment tracking and cold-chain temperature monitoring.

## Actors
- Administrator: user administration.
- Warehouse staff: products and stock levels.
- Logistics staff: shipments, delivery status and temperature readings.

## Functional requirements
1. Register users and verify login credentials.
2. Create products with unique SKU values and list inventory.
3. Adjust stock while preventing negative quantities.
4. Create shipments with unique tracking codes.
5. Record temperature readings and flag readings outside the allowed range.
6. Update shipment delivery status.

## Quality requirements
REST API, validated request schemas, relational persistence, clear HTTP errors and interactive OpenAPI documentation.

## Security note
This educational version hashes passwords using PBKDF2. Production deployment must add HTTPS, managed secrets, access tokens and enforced role-based authorization.
