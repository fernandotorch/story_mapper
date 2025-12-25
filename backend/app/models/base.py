from pydantic import BaseModel
from uuid import UUID


class CreateBaseEntity(BaseModel):
    name: str
    table_name: str

class BaseEntity(BaseModel):
    id: UUID