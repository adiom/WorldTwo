from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from models import GameStep
from database import get_db

router = APIRouter()

@router.post("/game/step/{world_id}")
def save_game_step(world_id: int, step_number: int, event_description: str, choices: dict, db: Session = Depends(get_db)):
    new_step = GameStep(world_id=world_id, step_number=step_number, event_description=event_description, choices=choices)
    db.add(new_step)
    db.commit()
    db.refresh(new_step)
    return new_step

@router.get("/game/{world_id}")
def get_game_steps(world_id: int, db: Session = Depends(get_db)):
    return db.query(GameStep).filter(GameStep.world_id == world_id).all()
