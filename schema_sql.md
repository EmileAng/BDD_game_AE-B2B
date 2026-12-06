# Untitled Diagram documentation
## Summary

- [Introduction](#introduction)
- [Database Type](#database-type)
- [Table Structure](#table-structure)
	- [characters](#characters)
	- [monsters](#monsters)
	- [waves](#waves)
	- [wave_monster](#wave_monster)
	- [saves](#saves)
	- [equipe_joueur_save](#equipe_joueur_save)
	- [characters_save](#characters_save)
	- [character_equipement_save](#character_equipement_save)
	- [equipe_monstre_save](#equipe_monstre_save)
	- [monstre_save](#monstre_save)
	- [inventaire_save](#inventaire_save)
	- [item_save](#item_save)
	- [scores](#scores)
	- [rarities](#rarities)
	- [items](#items)
	- [item_effect](#item_effect)
	- [effects](#effects)
	- [difficulty](#difficulty)
	- [dropables](#dropables)
	- [equipement_save](#equipement_save)
	- [monster_drop](#monster_drop)
- [Relationships](#relationships)
- [Database Diagram](#database-diagram)

## Introduction

## Database type

- **Database system:** SQLite
## Table structure

### characters

| Name        | Type         | Settings                       | References | Note |
| ----------- | ------------ | ------------------------------ | ---------- | ---- |
| **id**      | INTEGER      | 🔑 PK, not null, autoincrement |            |      |
| **name**    | VARCHAR(255) | null                           |            |      |
| **hp**      | INTEGER      | null                           |            |      |
| **defense** | INTEGER      | null                           |            |      |
| **attack**  | INTEGER      | null                           |            |      | 


### monsters

| Name          | Type         | Settings                       | References                    | Note |
| ------------- | ------------ | ------------------------------ | ----------------------------- | ---- |
| **id**        | INTEGER      | 🔑 PK, not null, autoincrement | fk_monsters_id_monstres_vague |      |
| **name**      | VARCHAR(255) | null                           |                               |      |
| **hp**        | INTEGER      | null                           |                               |      |
| **defense**   | INTEGER      | null                           |                               |      |
| **attack**    | INTEGER      | null                           |                               |      |
| **dropables** | INTEGER      | null                           |                               |      | 


### waves

| Name             | Type    | Settings                       | References                  | Note |
| ---------------- | ------- | ------------------------------ | --------------------------- | ---- |
| **id**           | INTEGER | 🔑 PK, not null, autoincrement | fk_vagues_id_monstres_vague |      |
| **start_number** | INTEGER | null                           |                             |      |
| **end_number**   | INTEGER | null                           |                             |      | 


### wave_monster

| Name           | Type    | Settings                       | References | Note |
| -------------- | ------- | ------------------------------ | ---------- | ---- |
| **id**         | INTEGER | 🔑 PK, not null, autoincrement |            |      |
| **id_wave**    | INTEGER | null                           |            |      |
| **id_monster** | INTEGER | null                           |            |      | 


### saves

| Name               | Type         | Settings                       | References                                  | Note |
| ------------------ | ------------ | ------------------------------ | ------------------------------------------- | ---- |
| **id**             | INTEGER      | 🔑 PK, not null, autoincrement |                                             |      |
| **player_name**    | VARCHAR(255) | null                           |                                             |      |
| **score**          | INTEGER      | null                           |                                             |      |
| **vague_actuelle** | INTEGER      | null                           |                                             |      |
| **id_equipe**      | INTEGER      | null                           | fk_saves_id_equipe_equipe_joueur            |      |
| **id_monstres**    | INTEGER      | null                           | fk_saves_id_monstres_id_equipe_monstre_save |      |
| **id_inventaire**  | INTEGER      | null                           |                                             |      | 


### equipe_joueur_save

| Name                  | Type    | Settings                       | References                                | Note |
| --------------------- | ------- | ------------------------------ | ----------------------------------------- | ---- |
| **id**                | INTEGER | 🔑 PK, not null, autoincrement |                                           |      |
| **id_character_save** | INTEGER | null                           | fk_equipe_joueur_id_characters_characters |      | 


### characters_save

| Name               | Type         | Settings                       | References | Note |
| ------------------ | ------------ | ------------------------------ | ---------- | ---- |
| **id**             | INTEGER      | 🔑 PK, not null, autoincrement |            |      |
| **name**           | VARCHAR(255) | null                           |            |      |
| **hp**             | INTEGER      | null                           |            |      |
| **defense**        | INTEGER      | null                           |            |      |
| **attack**         | INTEGER      | null                           |            |      |
| **id_equipements** | INTEGER      | null                           |            |      | 


### character_equipement_save

| Name                   | Type    | Settings                       | References                                                | Note |
| ---------------------- | ------- | ------------------------------ | --------------------------------------------------------- | ---- |
| **id**                 | INTEGER | 🔑 PK, not null, autoincrement | fk_equipement_save_id_characters_save                     |      |
| **id_equipement_save** | INTEGER | null                           | fk_character_equipement_save_id_item_save_equipement_save |      | 


### equipe_monstre_save

| Name                | Type    | Settings                       | References | Note |
| ------------------- | ------- | ------------------------------ | ---------- | ---- |
| **id**              | INTEGER | 🔑 PK, not null, autoincrement |            |      |
| **id_monstre_save** | INTEGER | null                           |            |      | 


### monstre_save

| Name     | Type         | Settings                       | References                                | Note |
| -------- | ------------ | ------------------------------ | ----------------------------------------- | ---- |
| **id**   | INTEGER      | 🔑 PK, not null, autoincrement | fk_monstre_save_id_id_equipe_monstre_save |      |
| **name** | VARCHAR(255) | null                           |                                           |      |
| **hp**   | INTEGER      | null                           |                                           |      | 


### inventaire_save

| Name        | Type    | Settings                       | References                  | Note |
| ----------- | ------- | ------------------------------ | --------------------------- | ---- |
| **id**      | INTEGER | 🔑 PK, not null, autoincrement | fk_inventaire_save_id_saves |      |
| **id_item** | INTEGER | null                           |                             |      | 


### item_save

| Name     | Type         | Settings                       | References                      | Note |
| -------- | ------------ | ------------------------------ | ------------------------------- | ---- |
| **id**   | INTEGER      | 🔑 PK, not null, autoincrement | fk_item_save_id_inventaire_save |      |
| **name** | VARCHAR(255) | null                           |                                 |      | 


### scores

| Name            | Type         | Settings                       | References | Note |
| --------------- | ------------ | ------------------------------ | ---------- | ---- |
| **id**          | INTEGER      | 🔑 PK, not null, autoincrement |            |      |
| **player_name** | VARCHAR(255) | null                           |            |      |
| **score**       | INTEGER      | null                           |            |      | 


### rarities

| Name          | Type         | Settings                       | References | Note |
| ------------- | ------------ | ------------------------------ | ---------- | ---- |
| **id**        | INTEGER      | 🔑 PK, not null, autoincrement |            |      |
| **name**      | VARCHAR(255) | null                           |            |      |
| **drop_rate** | REAL         | null                           |            |      | 


### items

| Name           | Type         | Settings                       | References                      | Note |
| -------------- | ------------ | ------------------------------ | ------------------------------- | ---- |
| **id**         | INTEGER      | 🔑 PK, not null, autoincrement |                                 |      |
| **name**       | VARCHAR(255) | null                           |                                 |      |
| **rarity**     | VARCHAR(255) | null                           |                                 |      |
| **item_type**  | VARCHAR(255) | null                           |                                 |      |
| **id_effects** | INTEGER      | null                           | fk_items_id_effects_item_effect |      |
| **consumable** | BOOLEAN      | null                           |                                 |      | 


### item_effect

| Name          | Type    | Settings                       | References | Note |
| ------------- | ------- | ------------------------------ | ---------- | ---- |
| **id**        | INTEGER | 🔑 PK, not null, autoincrement |            |      |
| **id_effect** | INTEGER | null                           |            |      | 


### effects

| Name      | Type         | Settings                       | References                | Note |
| --------- | ------------ | ------------------------------ | ------------------------- | ---- |
| **id**    | INTEGER      | 🔑 PK, not null, autoincrement | fk_effects_id_item_effect |      |
| **name**  | VARCHAR(255) | null                           |                           |      |
| **value** | INTEGER      | null                           |                           |      | 


### difficulty

| Name                   | Type    | Settings                       | References | Note |
| ---------------------- | ------- | ------------------------------ | ---------- | ---- |
| **id**                 | INTEGER | 🔑 PK, not null, autoincrement |            |      |
| **lap**                | INTEGER | null                           |            |      |
| **health_multiplier**  | REAL    | null                           |            |      |
| **attack_multiplier**  | REAL    | null                           |            |      |
| **defense_multiplier** | REAL    | null                           |            |      |
| **item_multiplier**    | REAL    | null                           |            |      | 


### dropables

| Name     | Type         | Settings                       | References | Note |
| -------- | ------------ | ------------------------------ | ---------- | ---- |
| **id**   | INTEGER      | 🔑 PK, not null, autoincrement |            |      |
| **name** | VARCHAR(255) | null                           |            |      | 


### equipement_save

| Name     | Type         | Settings                       | References | Note |
| -------- | ------------ | ------------------------------ | ---------- | ---- |
| **id**   | INTEGER      | 🔑 PK, not null, autoincrement |            |      |
| **name** | VARCHAR(255) | null                           |            |      | 


### monster_drop

| Name                      | Type    | Settings                       | References                             | Note |
| ------------------------- | ------- | ------------------------------ | -------------------------------------- | ---- |
| **id**                    | INTEGER | 🔑 PK, not null, autoincrement |                                        |      |
| **id_monsters_dropables** | INTEGER | null                           | fk_monster_drop_id_monsters_monsters   |      |
| **id_dropables**          | INTEGER | null                           | fk_monster_drop_id_dropables_dropables |      | 


## Relationships

- **monster_drop to monsters**: many_to_one
- **waves to wave_monster**: one_to_one
- **monsters to wave_monster**: many_to_one
- **saves to equipe_joueur_save**: one_to_one
- **equipe_joueur_save to characters_save**: one_to_many
- **character_equipement_save to characters_save**: one_to_one
- **saves to equipe_monstre_save**: one_to_one
- **monstre_save to equipe_monstre_save**: many_to_one
- **inventaire_save to saves**: one_to_one
- **item_save to inventaire_save**: many_to_one
- **items to item_effect**: one_to_many
- **effects to item_effect**: one_to_many
- **character_equipement_save to equipement_save**: one_to_many
- **monster_drop to dropables**: one_to_many

## Database Diagram

```mermaid
erDiagram
	monster_drop }o--|| monsters : references
	waves ||--|| wave_monster : references
	monsters }o--|| wave_monster : references
	saves ||--|| equipe_joueur_save : references
	equipe_joueur_save ||--o{ characters_save : references
	character_equipement_save ||--|| characters_save : references
	saves ||--|| equipe_monstre_save : references
	monstre_save }o--|| equipe_monstre_save : references
	inventaire_save ||--|| saves : references
	item_save }o--|| inventaire_save : references
	items ||--o{ item_effect : references
	effects ||--o{ item_effect : references
	character_equipement_save ||--o{ equipement_save : references
	monster_drop ||--o{ dropables : references

	characters {
		INTEGER id
		VARCHAR(255) name
		INTEGER hp
		INTEGER defense
		INTEGER attack
	}

	monsters {
		INTEGER id
		VARCHAR(255) name
		INTEGER hp
		INTEGER defense
		INTEGER attack
		INTEGER dropables
	}

	waves {
		INTEGER id
		INTEGER start_number
		INTEGER end_number
	}

	wave_monster {
		INTEGER id
		INTEGER id_wave
		INTEGER id_monster
	}

	saves {
		INTEGER id
		VARCHAR(255) player_name
		INTEGER score
		INTEGER vague_actuelle
		INTEGER id_equipe
		INTEGER id_monstres
		INTEGER id_inventaire
	}

	equipe_joueur_save {
		INTEGER id
		INTEGER id_character_save
	}

	characters_save {
		INTEGER id
		VARCHAR(255) name
		INTEGER hp
		INTEGER defense
		INTEGER attack
		INTEGER id_equipements
	}

	character_equipement_save {
		INTEGER id
		INTEGER id_equipement_save
	}

	equipe_monstre_save {
		INTEGER id
		INTEGER id_monstre_save
	}

	monstre_save {
		INTEGER id
		VARCHAR(255) name
		INTEGER hp
	}

	inventaire_save {
		INTEGER id
		INTEGER id_item
	}

	item_save {
		INTEGER id
		VARCHAR(255) name
	}

	scores {
		INTEGER id
		VARCHAR(255) player_name
		INTEGER score
	}

	rarities {
		INTEGER id
		VARCHAR(255) name
		REAL drop_rate
	}

	items {
		INTEGER id
		VARCHAR(255) name
		VARCHAR(255) rarity
		VARCHAR(255) item_type
		INTEGER id_effects
		BOOLEAN consumable
	}

	item_effect {
		INTEGER id
		INTEGER id_effect
	}

	effects {
		INTEGER id
		VARCHAR(255) name
		INTEGER value
	}

	difficulty {
		INTEGER id
		INTEGER lap
		REAL health_multiplier
		REAL attack_multiplier
		REAL defense_multiplier
		REAL item_multiplier
	}

	dropables {
		INTEGER id
		VARCHAR(255) name
	}

	equipement_save {
		INTEGER id
		VARCHAR(255) name
	}

	monster_drop {
		INTEGER id
		INTEGER id_monsters_dropables
		INTEGER id_dropables
	}
```