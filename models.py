from database import Base
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean, Float, Text
from sqlalchemy.orm import relationship
from datetime import datetime

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    email = Column(String, unique=True)
    username = Column(String, unique=True)
    hashed_password = Column(String)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    reservas = relationship("Reserva", back_populates="owner")
    mesas = relationship("Mesa", back_populates="owner")

class Reserva(Base):
    __tablename__ = "reservas"
    id = Column(Integer, primary_key=True)
    fecha = Column(DateTime)
    hora = Column(String)
    cantidad_personas = Column(Integer)
    owner_id = Column(Integer, ForeignKey("users.id"))
    owner = relationship("User", back_populates="reservas")
    mesa_id = Column(Integer, ForeignKey("mesas.id"))
    mesa = relationship("Mesa", back_populates="reservas")

class Mesa(Base):
    __tablename__ = "mesas"
    id = Column(Integer, primary_key=True)
    numero = Column(Integer)
    capacidad = Column(Integer)
    owner_id = Column(Integer, ForeignKey("users.id"))
    owner = relationship("User", back_populates="mesas")
    reservas = relationship("Reserva", back_populates="mesa")