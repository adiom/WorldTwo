from fastapi import FastAPI
from routes import world, npc, quests, game

app = FastAPI()

app.include_router(world.router)
app.include_router(npc.router)
app.include_router(quests.router)
app.include_router(game.router)
