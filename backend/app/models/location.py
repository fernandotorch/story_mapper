from app.models.base import BaseEntity, CreateBaseEntity


class LocationCreate(CreateBaseEntity):
    table_name: str = "locations"

class Location(LocationCreate, BaseEntity):
    pass