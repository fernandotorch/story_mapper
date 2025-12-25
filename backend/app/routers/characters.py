from fastapi import APIRouter
from app.models.character import CharacterCreate, Character
from app.models.organisation import Organisation
from app.services.entity_service import create_entity, read_entity, add_entities_relation

router = APIRouter(prefix="/characters", tags=["characters"])


@router.post("")
async def create_character(character: CharacterCreate):
    return create_entity(character)

@router.get("")
async def read_character(character_name: str):
    return read_entity("characters", character_name)

@router.patch("")
async def update_character(character_name: str):
    raise NotImplementedError

@router.delete("")
async def delete_character(character_name: str):
    raise NotImplementedError

@router.post("")
async def add_character_to_organisation(character: Character, organisation: Organisation):
    return add_entities_relation(character, organisation)