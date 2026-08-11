import random
import string
from contextlib import asynccontextmanager
from typing import List, Optional
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from .database import get_db
from .models import Reservation, MenuItem, ContactMessage
from .schemas import (
    ReservationCreate,
    ReservationResponse,
    ReservationStatusUpdate,
    MenuItemResponse,
    ContactMessageCreate,
    RestaurantInfo
)
from .seed import init_and_seed_db

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Initialize and seed database on startup
    init_and_seed_db()
    yield

# Initialize FastAPI App
app = FastAPI(
    title="La Gabbia Restaurant API",
    description="Fine Dining Italian Restaurant Backend API for Reservations, Menu & Contact",
    version="1.0.0",
    lifespan=lifespan
)

# Enable CORS for React Frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def generate_booking_code():
    chars = string.ascii_uppercase + string.digits
    return "LG-" + "".join(random.choices(chars, k=6))

@app.get("/api/health", tags=["Health"])
def health_check():
    return {"status": "ok", "restaurant": "La Gabbia Ristorante Italiano"}

@app.get("/api/info", response_model=RestaurantInfo, tags=["Restaurant Info"])
def get_restaurant_info():
    return RestaurantInfo(
        name="La Gabbia",
        tagline="Ristorante Italiano · Cucina Contemporanea",
        slogan="Burası, aceleye yer olmayan, sohbetlerin derinleştiği ve lezzetlerin damağınızda iz bıraktığı bir yer. Aynı İtalya gibi…",
        address="La Gabbia, Kültür Mah. 1381. Sk. No:11A, 35220 Konak / İzmir",
        phone="+90 538 773 3511",
        whatsapp="+90 538 773 3511",
        email="lagabbiarestaurant@gmail.com",
        working_hours="Pazartesi - Pazar: 17:30 - 01:00",
        cuisine="Fine Dining Italian & Taze El Açması Makarna"
    )

@app.get("/api/menu", response_model=List[MenuItemResponse], tags=["Menu"])
def get_menu(category: Optional[str] = None, db: Session = Depends(get_db)):
    query = db.query(MenuItem).filter(MenuItem.is_active == True)
    if category:
        query = query.filter(MenuItem.category == category)
    return query.all()

@app.post("/api/reservations", response_model=ReservationResponse, status_code=status.HTTP_201_CREATED, tags=["Reservations"])
def create_reservation(payload: ReservationCreate, db: Session = Depends(get_db)):
    code = generate_booking_code()
    
    new_res = Reservation(
        booking_code=code,
        name=payload.name,
        phone=payload.phone,
        email=payload.email,
        date=payload.date,
        time=payload.time,
        guests=payload.guests,
        area=payload.area,
        notes=payload.notes,
        status="pending"
    )
    
    db.add(new_res)
    db.commit()
    db.refresh(new_res)
    return new_res

@app.get("/api/reservations", response_model=List[ReservationResponse], tags=["Reservations"])
def list_reservations(status: Optional[str] = None, db: Session = Depends(get_db)):
    query = db.query(Reservation).order_by(Reservation.created_at.desc())
    if status:
        query = query.filter(Reservation.status == status)
    return query.all()

@app.patch("/api/reservations/{res_id}/status", response_model=ReservationResponse, tags=["Reservations"])
def update_reservation_status(res_id: int, payload: ReservationStatusUpdate, db: Session = Depends(get_db)):
    res = db.query(Reservation).filter(Reservation.id == res_id).first()
    if not res:
        raise HTTPException(status_code=404, detail="Rezervasyon bulunamadı")
    
    res.status = payload.status
    db.commit()
    db.refresh(res)
    return res

@app.post("/api/contact", tags=["Contact"])
def create_contact_message(payload: ContactMessageCreate, db: Session = Depends(get_db)):
    msg = ContactMessage(
        name=payload.name,
        phone=payload.phone,
        email=payload.email,
        message=payload.message
    )
    db.add(msg)
    db.commit()
    db.refresh(msg)
    return {"status": "success", "message": "Mesajınız başarıyla iletildi."}
