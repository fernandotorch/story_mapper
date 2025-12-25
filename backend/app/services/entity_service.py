import logging

from story_mapper.backend.app.core.db import supabase
from story_mapper.backend.app.relations import relations_map
from app.models.base import BaseEntity, CreateBaseEntity


logger = logging.getLogger(__name__)


def create_entity(entity_model: CreateBaseEntity):
    entity_params = entity_model.model_dump(exclude_unset=True)
    res = supabase.table(entity_model.table_name).insert(entity_params).execute()
    entity = res.data[0]
    logger.info("Created {}: {}".format(entity.table_name, entity.name))
    return entity

def read_entity(entity_table: str, entity_name: str):
    logger.info("{} requested".format(entity_name))
    res = supabase.table(entity_table).select().eq("name", entity_name).execute()
    entity = res.data[0]
    if not entity:
        logger.error("{} not found in {}".format(entity_name, entity_table))
    if entity:
        relations = relations_map.get(entity_table, {})
        for field, lookup in relations.items():
            join_lookup = supabase.table(lookup["join_table"]) \
                .select("{}".format(lookup["join_right"])) \
                .eq(lookup["join_left"], entity["id"]) \
                .execute().data
            target_ids = [join[lookup["join_right"]] for join in join_lookup]
            if target_ids:
                entity[field] = supabase.table(lookup["target_table"]) \
                                .select() \
                                .in_("id", target_ids) \
                                .execute().data
            else:
                entity[field] = []
    return entity

def add_entities_relation(entity1: BaseEntity, entity2: BaseEntity):
    logger.info("Adding {} to {}".format(entity2.name, entity1.name))

    entity1_relations = relations_map.get(entity1.table_name, {})
    new_relation = {}
    
    if not entity1_relations:
        logger.error("No relations possible for {}".format(entity1.table_name))
    else:
        if entity2.table_name in entity1_relations:
            relation_table = entity1_relations[entity2.table_name]
            join_table = relation_table["join_table"]
            join_left = relation_table["join_left"]
            join_right = relation_table["join_right"]
            existing_relation = supabase.table(join_table).select() \
                .eq(join_left, entity1.id) \
                .eq(join_right, entity2.id) \
                .execute().data
            if not existing_relation:
                new_relation = supabase.table(join_table).insert({
                    join_left: entity1.id,  
                    join_right: entity2.id 
                }).execute().data
            else:
                logger.info("Skipped add relation because it already exists")

        else:
            logger.error("No relation possible between {} and {}".format(entity1.table_name, entity2.table_name))
    return new_relation
