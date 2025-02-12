from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from models import Quest
from database import get_db
import random

router = APIRouter()

@router.post("/generate/quest/{world_id}")
def generate_quest(world_id: int, db: Session = Depends(get_db)):
    titles = ["Спасти деревню", "Найти древний артефакт", "Победить злодея"]
    description = "Выполнив этот квест, герой изменит судьбу мира."

    new_quest = Quest(title=random.choice(titles), description=description, world_id=world_id)
    db.add(new_quest)
    db.commit()
    db.refresh(new_quest)
    return new_quest

@router.get("/quests/{world_id}")
def get_quests(world_id: int, db: Session = Depends(get_db)):
    return db.query(Quest).filter(Quest.world_id == world_id).all()
