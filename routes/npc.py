from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from models import NPC, World
from database import get_db
import random

router = APIRouter()

@router.post("/generate/npc/{world_id}")
def generate_npc(world_id: int, db: Session = Depends(get_db)):
    names = ["Аргус", "Мелида", "Торвин"]
    roles = ["Воин", "Торговец", "Маг"]
    npc_data = {
        "personality": random.choice(["Дружелюбный", "Агрессивный", "Хитрый"]),
        "strength": random.randint(1, 10)
    }

    new_npc = NPC(name=random.choice(names), role=random.choice(roles), data=npc_data, world_id=world_id)
    db.add(new_npc)
    db.commit()
    db.refresh(new_npc)
    return new_npc

@router.get("/npc/{id}")
def get_npc(id: int, db: Session = Depends(get_db)):
    return db.query(NPC).filter(NPC.id == id).first()
