from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from datetime import datetime

class ReservationCreate(BaseModel):
    name: str = Field(..., min_length=2, example="Mario Rossi")
    phone: str = Field(..., min_length=5, example="+90 538 773 3511")
    email: Optional[str] = Field(None, example="mario@example.com")
    date: str = Field(..., example="2026-08-15")
    time: str = Field(..., example="20:00")
    guests: int = Field(2, ge=1, le=20, example=2)
    area: Optional[str] = Field("main", example="main")
    notes: Optional[str] = Field(None, example="Yıl dönümü kutlaması")

class ReservationResponse(BaseModel):
    id: int
    booking_code: str
    name: str
    phone: str
    email: Optional[str]
    date: str
    time: str
    guests: int
    area: str
    notes: Optional[str]
    status: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

class ReservationStatusUpdate(BaseModel):
    status: str = Field(..., example="confirmed")

class MenuItemResponse(BaseModel):
    id: int
    category: str
    name_it: str
    name_tr: Optional[str]
    name_en: Optional[str]
    desc_tr: Optional[str]
    desc_en: Optional[str]
    desc_it: Optional[str]
    price: str
    tags: Optional[str]
    wine_pairing: Optional[str]
    is_active: bool

    model_config = ConfigDict(from_attributes=True)

class ContactMessageCreate(BaseModel):
    name: str = Field(..., min_length=2)
    phone: Optional[str] = None
    email: Optional[str] = None
    message: str = Field(..., min_length=5)

class RestaurantInfo(BaseModel):
    name: str
    tagline: str
    slogan: str
    address: str
    phone: str
    whatsapp: str
    email: str
    working_hours: str
    cuisine: str
