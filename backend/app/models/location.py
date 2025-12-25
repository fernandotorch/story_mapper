from app.models.base import BaseEntity, CreateBaseEntity


class LocationCreate(CreateBaseEntity):
    table_name = "locations"

class Location(LocationCreate, BaseEntity):
    pass