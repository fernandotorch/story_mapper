import os
from dotenv import load_dotenv

from typing import Union
import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from supabase import create_client
from models import Character, CharacterCreate

load_dotenv()

app = FastAPI(port=8080)
db_url = os.getenv("SUPABASE_URL")
db_key = os.getenv("SUPABASE_SERVICE_KEY")
supabase = create_client(db_url, db_key)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/characters")
async def create_character(character: CharacterCreate):
    response = supabase.table("characters").insert(character.dict()).execute()
    print("Character {} created".format(character.name))
    return response.data


@app.get("/characters")
async def read_character(character_name: str):
    print("Character {} requested".format(character_name))
    response = supabase.table("characters").select().eq("name", character_name).execute()
    return response.data


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8080)