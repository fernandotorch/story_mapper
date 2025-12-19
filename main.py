import os
from dotenv import load_dotenv

from typing import Union
import uvicorn
from fastapi import FastAPI
from supabase import create_client
from models import Character

load_dotenv()

app = FastAPI(port=8080)
db_url = os.getenv("SUPABASE_URL")
db_key = os.getenv("SUPABASE_SERVICE_KEY")
supabase = create_client(db_url, db_key)


@app.post("/characters")
async def create_character(character: Character):
    response = supabase.table("characters").insert(character.dict()).execute()
    print("Character {} created".format(character.name))
    return response.data[0]


@app.get("/characters")
async def read_character(character_name: str):
    print("Character {} requested".format(character_name))
    return {character_name}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8080)