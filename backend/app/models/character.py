from app.models.base import BaseEntity, CreateBaseEntity


class CharacterCreate(CreateBaseEntity):
    job: str | None = None
    table_name = "characters"


class Character(CharacterCreate, BaseEntity):
    pass