from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from auth import get_current_user
from models import User, Reserva, Mesa
from schemas import MesaCreate, MesaResponse, MesaUpdate, ReservaCreate, ReservaResponse, ReservaUpdate, UserCreate, UserResponse

router = APIRouter()

@router.get("/", response_model=List[ReservaResponse])
async def read_reservas(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    reservas = db.query(Reserva).filter(Reserva.owner_id == current_user.id).all()
    return reservas

@router.post("/", response_model=ReservaResponse)
async def create_reserva(reserva: ReservaCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_reserva = Reserva(fecha=reserva.fecha, hora=reserva.hora, cantidad_personas=reserva.cantidad_personas, owner_id=current_user.id, mesa_id=reserva.mesa_id)
    db.add(db_reserva)
    db.commit()
    db.refresh(db_reserva)
    return db_reserva

@router.get("/{reserva_id}", response_model=ReservaResponse)
async def read_reserva(reserva_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_reserva = db.query(Reserva).filter(Reserva.id == reserva_id).filter(Reserva.owner_id == current_user.id).first()
    if db_reserva is None:
        raise HTTPException(status_code=404, detail="Reserva no encontrada")
    return db_reserva

@router.put("/{reserva_id}", response_model=ReservaResponse)
async def update_reserva(reserva_id: int, reserva: ReservaUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_reserva = db.query(Reserva).filter(Reserva.id == reserva_id).filter(Reserva.owner_id == current_user.id).first()
    if db_reserva is None:
        raise HTTPException(status_code=404, detail="Reserva no encontrada")
    if reserva.fecha:
        db_reserva.fecha = reserva.fecha
    if reserva.hora:
        db_reserva.hora = reserva.hora
    if reserva.cantidad_personas:
        db_reserva.cantidad_personas = reserva.cantidad_personas
    if reserva.mesa_id:
        db_reserva.mesa_id = reserva.mesa_id
    db.commit()
    db.refresh(db_reserva)
    return db_reserva

@router.delete("/{reserva_id}")
async def delete_reserva(reserva_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_reserva = db.query(Reserva).filter(Reserva.id == reserva_id).filter(Reserva.owner_id == current_user.id).first()
    if db_reserva is None:
        raise HTTPException(status_code=404, detail="Reserva no encontrada")
    db.delete(db_reserva)
    db.commit()
    return {"message": "Reserva eliminada"}

@router.get("/mesas/", response_model=List[MesaResponse])
async def read_mesas(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    mesas = db.query(Mesa).filter(Mesa.owner_id == current_user.id).all()
    return mesas

@router.post("/mesas/", response_model=MesaResponse)
async def create_mesa(mesa: MesaCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_mesa = Mesa(numero=mesa.numero, capacidad=mesa.capacidad, owner_id=current_user.id)
    db.add(db_mesa)
    db.commit()
    db.refresh(db_mesa)
    return db_mesa

@router.get("/mesas/{mesa_id}", response_model=MesaResponse)
async def read_mesa(mesa_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_mesa = db.query(Mesa).filter(Mesa.id == mesa_id).filter(Mesa.owner_id == current_user.id).first()
    if db_mesa is None:
        raise HTTPException(status_code=404, detail="Mesa no encontrada")
    return db_mesa

@router.put("/mesas/{mesa_id}", response_model=MesaResponse)
async def update_mesa(mesa_id: int, mesa: MesaUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_mesa = db.query(Mesa).filter(Mesa.id == mesa_id).filter(Mesa.owner_id == current_user.id).first()
    if db_mesa is None:
        raise HTTPException(status_code=404, detail="Mesa no encontrada")
    if mesa.numero:
        db_mesa.numero = mesa.numero
    if mesa.capacidad:
        db_mesa.capacidad = mesa.capacidad
    db.commit()
    db.refresh(db_mesa)
    return db_mesa

@router.delete("/mesas/{mesa_id}")
async def delete_mesa(mesa_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_mesa = db.query(Mesa).filter(Mesa.id == mesa_id).filter(Mesa.owner_id == current_user.id).first()
    if db_mesa is None:
        raise HTTPException(status_code=404, detail="Mesa no encontrada")
    db.delete(db_mesa)
    db.commit()
    return {"message": "Mesa eliminada"}