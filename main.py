from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Dict
import time

app = FastAPI()

# In-memory store (resets on deploy, but fine for testing)
store: Dict[str, dict] = {}

class Item(BaseModel):
    id: str
    score: int
    name: str

@app.get("/")
def read_root():
    return {"status": "alive", "timestamp": time.time()}

@app.get("/leaderboard")
def get_leaderboard(limit: int = 100):
    items = list(store.values())
    items.sort(key=lambda x: x["score"], reverse=True)
    return {"leaderboard": items[:limit], "count": len(items)}

@app.post("/score")
def post_score(item: Item):
    store[item.id] = {"id": item.id, "score": item.score, "name": item.name}
    return {"status": "ok", "item": store[item.id]}