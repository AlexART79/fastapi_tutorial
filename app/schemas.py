from pydantic import BaseModel, Field
from enum import Enum


class ShipmentStatus(str, Enum):
    PLACED = "placed"
    SHIPPED = "shipped"
    IN_TRANSIT = "in transit"
    OUT_FOR_DELIVERY = "out for delivery"
    DELIVERED = "delivered"
    RETURNED = "returned"

class Address(BaseModel):
    zip_code: int
    country: str = Field(description="2 letter country code", min_length=2, max_length=2)
    city: str
    address_line: str = Field(description="Street address, including street name and number", min_length=5)

class BaseShipment(BaseModel):
    title: str = Field(description="Package title", min_length=3, max_length=100)  # title must be between 1 and 100 characters
    weight: float = Field(description="Weight of the package in kg", ge=0.1, le=25.0)  # weight must be less than or equal to 25.0
    destination: Address = Field(description="Destination address")

class ShipmentCreate(BaseShipment):
    pass

class ShipmentRead(ShipmentCreate):
    status: ShipmentStatus

class ShipmentStatusUpdate(BaseModel):
    status: ShipmentStatus

class CreateShipmentResponse(BaseModel):
    shipment_id: int

class GeneralApiMessageResponse(BaseModel):
    message: str
