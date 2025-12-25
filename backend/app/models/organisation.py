from app.models.base import BaseEntity, CreateBaseEntity


class OrganisationCreate(CreateBaseEntity):
    table_name: str = "organisations"

class Organisation(OrganisationCreate, BaseEntity):
    pass