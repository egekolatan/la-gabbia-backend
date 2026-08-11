from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean
from .database import Base

class Reservation(Base):
    __tablename__ = "reservations"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    booking_code = Column(String(20), unique=True, index=True)
    name = Column(String(100), nullable=False)
    phone = Column(String(30), nullable=False)
    email = Column(String(100), nullable=True)
    date = Column(String(20), nullable=False)
    time = Column(String(10), nullable=False)
    guests = Column(Integer, default=2)
    area = Column(String(50), default="main")  # main, arch, chefs, terrace
    notes = Column(Text, nullable=True)
    status = Column(String(20), default="pending")  # pending, confirmed, cancelled, seated
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

class MenuItem(Base):
    __tablename__ = "menu_items"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    category = Column(String(50), index=True)  # degustazione, antipasti, primi, secondi, dolci, bevande
    name_it = Column(String(150), nullable=False)
    name_tr = Column(String(150), nullable=True)
    name_en = Column(String(150), nullable=True)
    desc_tr = Column(Text, nullable=True)
    desc_en = Column(Text, nullable=True)
    desc_it = Column(Text, nullable=True)
    price = Column(String(50), nullable=False)
    tags = Column(String(200), nullable=True)  # Comma separated
    wine_pairing = Column(String(150), nullable=True)
    is_active = Column(Boolean, default=True)

class ContactMessage(Base):
    __tablename__ = "contact_messages"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    phone = Column(String(30), nullable=True)
    email = Column(String(100), nullable=True)
    message = Column(Text, nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
