from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class UserCreate(BaseModel):
    email: EmailStr
    username: str
    password: str

class UserResponse(BaseModel):
    id: int
    email: EmailStr
    username: str
    is_active: bool

    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str

class ReservaCreate(BaseModel):
    fecha: datetime
    hora: str
    cantidad_personas: int
    mesa_id: int

class ReservaUpdate(BaseModel):
    fecha: Optional[datetime]
    hora: Optional[str]
    cantidad_personas: Optional[int]
    mesa_id: Optional[int]

class ReservaResponse(BaseModel):
    id: int
    fecha: datetime
    hora: str
    cantidad_personas: int
    owner_id: int
    mesa_id: int

    class Config:
        from_attributes = True

class MesaCreate(BaseModel):
    numero: int
    capacidad: int

class MesaUpdate(BaseModel):
    numero: Optional[int]
    capacidad: Optional[int]

class MesaResponse(BaseModel):
    id: int
    numero: int
    capacidad: int
    owner_id: int

    class Config:
        from_attributes = True