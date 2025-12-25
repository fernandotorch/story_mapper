from fastapi import APIRouter
from app.models.organisation import OrganisationCreate
from app.services.entity_service import create_entity, read_entity

router = APIRouter(prefix="/organisations", tags=["organisations"])


@router.post("")
async def create_organisation(organisation: OrganisationCreate):
    return create_entity(organisation)

@router.get("")
async def read_organisation(organisation_name: str):
    return read_entity("organisations", organisation_name)

@router.patch("")
async def update_organisation(organisation_name: str):
    raise NotImplementedError

@router.delete("")
async def delete_organisation(organisation_name: str):
    raise NotImplementedError