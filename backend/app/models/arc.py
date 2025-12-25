from app.models.base import BaseEntity, CreateBaseEntity


class ArcCreate(CreateBaseEntity):
    table_name = "arcs"

class Arc(ArcCreate, BaseEntity):
    pass