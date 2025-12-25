from app.models.base import BaseEntity, CreateBaseEntity


class ArcCreate(CreateBaseEntity):
    table_name: str = "arcs"

class Arc(ArcCreate, BaseEntity):
    pass