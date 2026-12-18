"""The Dugout web API."""
 
from fastapi import FastAPI, HTTPException
 
from dugout.loader import load_players
 
app = FastAPI(
    title="Dugout API",
    version="2.0",
    description="Browse the PSL player pool.",
)
 
# Loaded once, at startup, not on every request
players = load_players("data/players.csv")
 
 
@app.get("/health")
def health():
    """Say that the server is up."""
 
    return {"status": "ok", "players": len(players)}
