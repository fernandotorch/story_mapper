from pydantic import BaseModel


class Event(BaseModel):
    id: int
    name: str
    arc: int | None = None
    location: int | None = None

class Arc(BaseModel):
    id: int
    name: str
    events: list[int] | None = None

class Location(BaseModel):
    id: int
    name: str
    description: str | None = None
    events: list[int] | None = None

class Character(BaseModel):
    id: int
    name: str
    organisations: list[int] | None = None
    job: str | None = None

class Organisation(BaseModel):
    id: int
    name: str
    characters: list[int] | None = None





