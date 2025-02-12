from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from models import World
from database import get_db
import random

router = APIRouter()

@router.post("/generate/world")
def generate_world(db: Session = Depends(get_db)):
    names = ["Земли Элиона", "Континент Таргос", "Империя Драконов"]
    description = "Мир, полный приключений и опасностей."
    world_data = {
        "climate": random.choice(["Холодный", "Умеренный", "Жаркий"]),
        "factions": ["Империя", "Братство Теней", "Свободные города"]
    }

    new_world = World(name=random.choice(names), description=description, data=world_data)
    db.add(new_world)
    db.commit()
    db.refresh(new_world)
    return new_world

@router.get("/worlds")
def get_worlds(db: Session = Depends(get_db)):
    return db.query(World).all()

@router.get("/world/{id}")
def get_world(id: int, db: Session = Depends(get_db)):
    return db.query(World).filter(World.id == id).first()
