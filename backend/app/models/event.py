from app.models.base import BaseEntity, CreateBaseEntity


class EventCreate(CreateBaseEntity):
    table_name = "events"

class Event(EventCreate, BaseEntity):
    pass