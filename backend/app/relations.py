relations_map = {
    "characters": {
        "organisations": {
            "join_table": "character_organisations",
            "join_left": "character_id",
            "join_right": "organisation_id",
            "target_table": "organisations"
        }
    },
    "organisations": {
        "characters": {
            "join_table": "character_organisations",
            "join_left": "organisation_id",
            "join_right": "character_id",
            "target_table": "characters"
        }       
    }
}