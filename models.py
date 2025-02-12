from sqlalchemy import Column, Integer, String, ForeignKey, JSON
from sqlalchemy.orm import relationship
from database import Base

class World(Base):
    __tablename__ = "worlds"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    description = Column(String)
    data = Column(JSON)  # Дополнительные параметры мира (фракции, история и т. д.)

    npcs = relationship("NPC", back_populates="world")
    quests = relationship("Quest", back_populates="world")

class NPC(Base):
    __tablename__ = "npcs"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    role = Column(String)
    data = Column(JSON)  # Характеристики NPC
    world_id = Column(Integer, ForeignKey("worlds.id"))

    world = relationship("World", back_populates="npcs")

class Quest(Base):
    __tablename__ = "quests"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    description = Column(String)
    status = Column(String, default="available")
    world_id = Column(Integer, ForeignKey("worlds.id"))

    world = relationship("World", back_populates="quests")

class GameStep(Base):
    __tablename__ = "game_steps"

    id = Column(Integer, primary_key=True, index=True)
    world_id = Column(Integer, ForeignKey("worlds.id"))
    step_number = Column(Integer)
    event_description = Column(String)
    choices = Column(JSON)  # Доступные варианты действий
