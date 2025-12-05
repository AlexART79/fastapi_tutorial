from typing import Any

from fastapi import FastAPI, HTTPException
from scalar_fastapi import get_scalar_api_reference

from .schemas import ShipmentCreate, ShipmentRead, ShipmentStatus, ShipmentStatusUpdate, CreateShipmentResponse, \
    GeneralApiMessageResponse

app = FastAPI()

shipments: dict[int, Any] = {
    1: {
        "title": "laptop",
        "weight": 2.5,
        "destination": {
            "zip_code": 94103,
            "country": "US",
            "city": "San Francisco",
            "address_line": "Market St, 123",
        },
        "status": "in transit",
    },
    2: {
        "title": "smartphone",
        "weight": 0.4,
        "destination": {
            "zip_code": 10001,
            "country": "US",
            "city": "New York",
            "address_line": "5th Ave, 350",
        },
        "status": "delivered",
    },
    3: {
        "title": "office chair",
        "weight": 15.0,
        "destination": {
            "zip_code": 60601,
            "country": "US",
            "city": "Chicago",
            "address_line": "Michigan Ave 200, 12",
        },
        "status": "placed",
    },
    4: {
        "title": "books",
        "weight": 8.2,
        "destination": {
            "zip_code": 90001,
            "country": "US",
            "city": "Los Angeles",
            "address_line": "Sunset Blvd 500, 8",
        },
        "status": "in transit",
    },
    5: {
        "title": "monitor",
        "weight": 6.0,
        "destination": {
            "zip_code": 75201,
            "country": "US",
            "city": "Dallas",
            "address_line": "Elm St 400, 20",
        },
        "status": "shipped",
    },
    6: {
        "title": "printer",
        "weight": 9.5,
        "destination": {
            "zip_code": 33101,
            "country": "US",
            "city": "Miami",
            "address_line": "Ocean Dr 600, 15",
        },
        "status": "delivered",
    },
}

# get endpoint with query parameter which is not mandatory: GET /shipment?limit=3 | GET /shipment
@app.get("/shipment", response_model=dict[int, ShipmentRead])
def get_shipments(limit: int | None = None):
    if limit:
        keys = list(shipments.keys())[:limit]
        vals = list(shipments.values())[:limit]

        return dict(zip(keys, vals))

    return shipments

# get endpoint with path parameter: GET /shipment/123
@app.get("/shipment/{shipment_id}", response_model=ShipmentRead)
def get_shipment(shipment_id: int):
    if shipment_id not in shipments:
        raise HTTPException(status_code=404, detail="Shipment not found")
    return shipments[shipment_id]

# get endpoint with both path and query parameters : GET /shipment/detail/123?field_name=status
@app.get("/shipment/detail/{shipment_id}", response_model=None)
def get_shipment_detail(shipment_id: int, field_name: str):
    if shipment_id not in shipments:
        raise HTTPException(status_code=404, detail="Shipment not found")

    if field_name not in shipments[shipment_id]:
        raise HTTPException(status_code=400, detail="Field not found in shipment")

    return {field_name: shipments[shipment_id].get(field_name)}

# post endpoint to create a new shipment:  POST /shipment --body '{"title": "tablet", ...}'
@app.post("/shipment", response_model=CreateShipmentResponse)
def create_shipment(shipment: ShipmentCreate):
    new_id = max(shipments.keys()) + 1
    new_shipment = {
        "title": shipment.title,
        "weight": shipment.weight,
        "destination": shipment.destination,
        "status": ShipmentStatus.PLACED,
    }
    shipments[new_id] = new_shipment
    return {"shipment_id": new_id}

# delete endpoint to delete a shipment by id:  DELETE /shipment/123
@app.delete("/shipment/{shipment_id}", response_model=GeneralApiMessageResponse)
def delete_shipment(shipment_id: int):
    if shipment_id not in shipments:
        raise HTTPException(status_code=404, detail="Shipment not found")

    del shipments[shipment_id]
    return {"message": "Shipment deleted"}

# patch endpoint to update shipment status only: PATCH /shipment/123/status
@app.patch("/shipment/{shipment_id}/status", response_model=ShipmentRead)
def update_shipment_status(shipment_id: int, status: ShipmentStatusUpdate):
    if shipment_id not in shipments:
        raise HTTPException(status_code=404, detail="Shipment not found")

    shipment = shipments.get(shipment_id)
    if shipment:
        shipment["status"] = status.status

    return shipment


# scalar docs endpoint: .../scalar-docs
@app.get("/scalar-docs", include_in_schema=False)
def get_scalar_api():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title="Scalar API docs",
    )
