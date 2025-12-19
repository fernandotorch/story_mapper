from pydantic import BaseModel
from uuid import UUID


class Event(BaseModel):
    name: str
    arc: int | None = None
    location: int | None = None

class Arc(BaseModel):
    name: str
    events: list[int] | None = None

class Location(BaseModel):
    name: str
    description: str | None = None
    events: list[int] | None = None

class CharacterCreate(BaseModel):
    name: str
    organisations: list[int] | None = None
    job: str | None = None

class Character(CharacterCreate):
    id: UUID

class Organisation(BaseModel):
    name: str
    characters: list[int] | None = None





