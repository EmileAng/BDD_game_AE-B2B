"""Couche d'accès aux données MongoDB (DTO + requêtes).

Les classes de ce fichier représentent les documents stockés en base.
Les classes de jeu (game_classes.py) sont construites à partir de ces DTO.
"""
from dataclasses import dataclass
from typing import Dict, List, Any, Optional, TYPE_CHECKING
from unittest import result

if TYPE_CHECKING:
    from game_classes import Enemy, Equipable, Consumable


def to_dict(obj) -> Dict[str, Any]:
    return [dict(item) for item in obj]

@dataclass
class CharacterDB:
    name: str
    hp: int
    defense: int
    attack: int

    def __dict__(self):
        return {
            "name": self.name,
            "hp": self.hp,
            "defense": self.defense,
            "attack": self.attack
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "CharacterDB":
        return cls(
            name=data["name"],
            hp=data["hp"],
            defense=data["defense"],
            attack=data["attack"]
        )

    @classmethod
    def find_by_name(cls, db, name: str) -> Optional["CharacterDB"]:
        db.execute("""SELECT * FROM characters WHERE name = ?""", (name,))
        result = db.fetchone()
        return cls.from_dict(result) if result else None

    @classmethod
    def find_all(cls, db) -> List["CharacterDB"]:
        db.execute("""SELECT * FROM characters""")
        results = db.fetchall()
        return [cls.from_dict(result) for result in results]


@dataclass
class MonsterDB:
    name: str
    hp: int
    defense: int
    attack: int
    dropable: List["Item"]

    def __dict__(self):
        return {
            "name": self.name,
            "hp": self.hp,
            "defense": self.defense,
            "attack": self.attack,
            "dropable": [item.name for item in self.dropable]
        }

    @classmethod
    def from_dict(cls, db, data: Dict) -> "MonsterDB":
        return cls(
            name=data["name"],
            hp=data["hp"],
            defense=data["defense"],
            attack=data["attack"],
            dropable=[Item.get_from_name(db, item_name)
                      for item_name in data.get("dropable", [])]
        )

    @classmethod
    def find_all(cls, db) -> List["MonsterDB"]:
        return [cls.from_dict(db, result) for result in db["monsters"].find()]

    @classmethod
    def find_by_name(cls, db, name: str) -> Optional["MonsterDB"]:
        db.execute("""SELECT * FROM monsters
        JOIN dropables 
        ON  monsters.id_dropables = dropables.id
        WHERE monsters.name = ?""", (name,))
        result = db.fetchone()
        return cls.from_dict(db, result) if result else None

    def to_enemy(self, db, difficulty: "Difficulty") -> "Enemy":
        """Construit un ennemi de jeu avec les multiplicateurs du lap appliqués."""
        from game_classes import Enemy

        hp = int(self.hp * difficulty.health_multiplier)
        return Enemy(
            name=self.name,
            hp=hp,
            max_hp=hp,
            attack=int(self.attack * difficulty.attack_multiplier),
            defense=int(self.defense * difficulty.defense_multiplier),
            dropables=[item.to_game_item(db, difficulty.item_multiplier)
                       for item in self.dropable]
        )


@dataclass
class ScoreDB:
    player_name: str
    score: int

    def __dict__(self):
        return {
            "player_name": self.player_name,
            "score": self.score
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "ScoreDB":
        return cls(player_name=data["player_name"], score=data["score"])

    @classmethod
    def get_leaderboard(cls, db, limit: int = 10) -> List["ScoreDB"]:
        results = db["scores"].find().sort("score", -1).limit(limit)
        return [cls.from_dict(result) for result in results]

    def save(self, db) -> None:
        db["scores"].insert_one(self.__dict__())


@dataclass
class CharacterSaveDB:
    name: str
    hp: int
    equipement: List["Item"]

    def __dict__(self):
        return {
            "name": self.name,
            "hp": self.hp,
            "equipement": [item.name for item in self.equipement]
        }

    @classmethod
    def from_dict(cls, db, data: Dict[str, Any]) -> "CharacterSaveDB":
        return cls(
            name=data["name"],
            hp=data["hp"],
            equipement=[Item.get_from_name(db, item_name)
                        for item_name in data.get("equipement", [])]
        )


@dataclass
class MonsterSaveDB:
    name: str
    hp: int

    def __dict__(self):
        return {
            "name": self.name,
            "hp": self.hp
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "MonsterSaveDB":
        return cls(name=data["name"], hp=data["hp"])


@dataclass
class SaveDB:
    player_name: str
    score: int
    equipe: List[CharacterSaveDB]
    monsters: List[MonsterSaveDB]
    inventaire: List["Item"]
    vague_actuelle: int = 1

    def __dict__(self):
        return {
            "player_name": self.player_name,
            "score": self.score,
            "vague_actuelle": self.vague_actuelle,
            "equipe": [char.__dict__() for char in self.equipe],
            "monsters": [mon.__dict__() for mon in self.monsters],
            "inventaire": [item.name for item in self.inventaire]
        }

    @classmethod
    def from_dict(cls, db, data: Dict[str, Any]) -> "SaveDB":
        return cls(
            player_name=data["player_name"],
            score=data.get("score", 0),
            vague_actuelle=data.get("vague_actuelle", 1),
            equipe=[CharacterSaveDB.from_dict(db, char)
                    for char in data.get("equipe", [])],
            monsters=[MonsterSaveDB.from_dict(mon)
                      for mon in data.get("monsters", [])],
            inventaire=[Item.get_from_name(db, item_name)
                        for item_name in data.get("inventaire", [])]
        )

    @classmethod
    def find_all(cls, db) -> List["SaveDB"]:
        # récupérer les sauvegardes de tous les joueurs
        db.execute("""SELECT player_name, score, vague_actuelle FROM saves""")
        names = to_dict(db.fetchall())
        print(f"Names: {names}")
        # pour chaque score, récupérer les détails complets de la sauvegarde
        for name in names:
            db.execute("""SELECT characters_save.name, characters_save.hp, characters_save.defense, characters_save.attack 
            FROM saves
            JOIN equipe_joueur_save
            ON saves.id_equipe = equipe_joueur_save.id
            JOIN characters_save 
            ON equipe_joueur_save.id_character_save = characters_save.id
            JOIN equipement_save
            ON characters_save.id_equipements = equipement_save.id
            WHERE player_name = ?""", (name["player_name"],))
            team = to_dict(db.fetchall())
            print(f"Team for player {name['player_name']}: {team}")

        return [cls.from_dict(db, result)
                for result in db["saves"].find().sort("player_name", 1)]

    @classmethod
    def find_by_player(cls, db, player_name: str) -> Optional["SaveDB"]:
        result = db["saves"].find_one({"player_name": player_name})
        return cls.from_dict(db, result) if result else None

    def save(self, db) -> None:
        # Une seule sauvegarde par joueur : on écrase l'ancienne
        db["saves"].replace_one(
            {"player_name": self.player_name},
            self.__dict__(),
            upsert=True
        )

    @classmethod
    def delete(cls, db, player_name: str) -> None:
        db["saves"].delete_one({"player_name": player_name})


@dataclass
class Item:
    name: str
    item_type: str
    rarity: str
    effect: Dict[str, int]
    consumable: bool

    def __dict__(self):
        return {
            "name": self.name,
            "item_type": self.item_type,
            "rarity": self.rarity,
            "effect": self.effect,
            "consumable": self.consumable
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Item":
        return cls(
            name=data["name"],
            item_type=data["item_type"],
            rarity=data["rarity"],
            effect={data["effect"]: data["value"]},
            consumable=data["consumable"]
        )

    @classmethod
    def get_drop_rate(cls, db, rarity: str) -> float:
        db.execute("""SELECT drop_rate FROM rarities WHERE name = ?""", (rarity,))
        rarity_record = to_dict([db.fetchone()])
        rarity_record = rarity_record[0] 
        print(f"rarity record: {rarity_record}")
        if rarity_record is None:
            raise ValueError(f"Rareté inconnue : {rarity}")
        return float(rarity_record.get("drop_rate", 0))

    @classmethod
    def get_from_name(cls, db, name: str) -> "Item":
        db.execute("""SELECT items.name, items.item_type, items.rarity, items.consumable, effects.name AS effect, effects.value AS value FROM items
        JOIN item_effect 
        ON items.id_effects = item_effect.id
        JOIN effects
        ON item_effect.id_effect = effects.id
        WHERE items.name = ?""", (name,))
        item_data = db.fetchone()
        print(f"item data{item_data}")
        if item_data is None:
            raise ValueError(f"Item inconnu : {name}")
        item_data = to_dict([item_data])[0]
        print(f"item data after to_dict: {item_data}")
        return cls.from_dict(item_data)

    def to_game_item(self, db, item_multiplier: float = 1.0) -> "Equipable | Consumable":
        from game_classes import Consumable, Equipable

        item_class = Consumable if self.consumable else Equipable
        drop_rate = min(1.0, Item.get_drop_rate(
            db, self.rarity) * item_multiplier)
        return item_class(
            name=self.name,
            item_type=self.item_type,
            stats=dict(self.effect),
            drop_rate=drop_rate,
            rarity=self.rarity
        )


@dataclass
class VagueDB:
    start_number: int
    end_number: int
    monsters: List[MonsterDB]

    def __dict__(self):
        return {
            "start_number": self.start_number,
            "end_number": self.end_number,
            "monsters": [mon.__dict__() for mon in self.monsters]
        }

    @classmethod
    def find_wave_number(cls, db, vague_actuelle: int) -> int:
        """Ramène le numéro de vague dans [1, max_wave] (les vagues bouclent à chaque lap)."""
        max_wave = cls._get_max_wave(db)
        return (vague_actuelle - 1) % max_wave + 1

    @classmethod
    def get_lap(cls, db, vague_actuelle: int) -> int:
        return (vague_actuelle - 1) // cls._get_max_wave(db) + 1
    
    @classmethod
    def merge_monster_dicts(cls, wave_list: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        print(f"wave_list before merge: {wave_list}")
        monsters = wave_list.copy()
        if not wave_list:
            raise ValueError("La liste des vagues est vide")
        for i, monster in enumerate(monsters):
            monster.pop("start_number", None)
            monster.pop("end_number", None)
        merged_monsters = {}
        for monster in monsters:
            key = monster['name']
            if key not in merged_monsters:
                merged_monsters[key] = {
                    "name": monster["name"],
                    "hp": monster["hp"],
                    "defense": monster["defense"],
                    "attack": monster["attack"],
                    "dropable": []
                    }
            merged_monsters[key]["dropable"].append(monster['dropable'])
        print(f"merged_monsters: {list(merged_monsters.values())}")
        return list(merged_monsters.values())
        
        

            
        



        
        # for i, monster in enumerate(monsters):
        #     monster["dropable"] = [monster["dropable"]]
        #     if i > 0 and monster["name"] == monsters[i-1]["name"]:
        #         monsters[i-1]["dropable"].append(monster["dropable"][0])
        #         monsters.pop(i)
        #     if i > 0 and monster["name"] != monsters[i-1]["name"]:
        #         monster["dropable"] = [monster["dropable"]]
            
        # for item in wave_list:
        #     item["monsters"] = item.pop("name")
        # pour chaque item dans la liste de vagues
        # for i, item in enumerate(wave_list):
        #     if i == 0:
        #         pass
        #     # si le nom de la liste est équivalent à celui de liste-1
        #     if wave_list[i-1]['monsters'] == item['monsters']:
        #         wave_list[i-1]['monsters'] += (item['monsters'])
        #         wave_list.pop(i)

        # print(f"\n\ntest result: {wave_list}\n\n")
            # on ajoute à dropable le nom de l'item et on supprime le doublon
        return wave_list

            
        
    @classmethod
    def get_wave(cls, db, vague_bornee: int) -> Dict[str, Any]:
        db.execute("""SELECT waves.start_number, waves.end_number, monsters.name, monsters.hp, monsters.defense, monsters.attack, dropables.name AS dropable FROM wave_monster
        JOIN waves
        ON wave_monster.id_wave = waves.id
        JOIN monsters
        ON wave_monster.id_monster = monsters.id
        JOIN monster_drop
        ON monsters.dropables = monster_drop.id_monsters_dropables
        JOIN dropables
        ON monster_drop.id_dropables = dropables.id
        WHERE waves.start_number <= ? AND waves.end_number >= ?""", (vague_bornee, vague_bornee))
        wave = to_dict(db.fetchall())
        monsters = cls.merge_monster_dicts(wave)
        db.execute("SELECT start_number, end_number FROM waves WHERE start_number <= ? AND end_number >= ?", (vague_bornee, vague_bornee))
        start_end = to_dict(db.fetchall())
        print(f"start_end: {start_end}")
        wave = start_end[0] 
        wave['monsters'] = monsters
        print(f"start_end after adding monsters: {wave}")
        if wave is None:
            raise ValueError(f"Aucune vague trouvée pour le numéro {vague_bornee}")
        return wave

    @classmethod
    def get_enemies(cls, db, vague_bornee: int, lap: int) -> List["Enemy"]:
        wave = cls.get_wave(db, vague_bornee)
        print(f"vague de type {type(wave)}")
        difficulty = Difficulty.get_difficulty(db, lap)
        print(f"Wave: {wave}, Difficulty: {difficulty}")
        possible_monsters = [MonsterDB.from_dict(db, mon)
                             for mon in wave.get("monsters", [])]
        print(f"Possible monsters: {possible_monsters}")
        return [mon.to_enemy(db, difficulty) for mon in possible_monsters]

    @classmethod
    def _get_max_wave(cls, db) -> int:
        db.execute("SELECT MAX(end_number) FROM waves")
        max_wave_record = db.fetchone()
        if max_wave_record is None or max_wave_record[0] is None:
            raise ValueError(
                "Impossible de déterminer le nombre maximum de vagues")
        return max_wave_record[0] or 1


@dataclass
class Difficulty:
    lap: int
    health_multiplier: float
    attack_multiplier: float
    defense_multiplier: float
    item_multiplier: float

    def __dict__(self):
        return {
            "lap": self.lap,
            "health_multiplier": self.health_multiplier,
            "attack_multiplier": self.attack_multiplier,
            "defense_multiplier": self.defense_multiplier,
            "item_multiplier": self.item_multiplier
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Difficulty":
        return cls(
            lap=data["lap"],
            health_multiplier=data["health_multiplier"],
            attack_multiplier=data["attack_multiplier"],
            defense_multiplier=data["defense_multiplier"],
            item_multiplier=data["item_multiplier"]
        )

    @classmethod
    def get_difficulty(cls, db, lap: int) -> "Difficulty":
        db.execute("SELECT lap, health_multiplier, attack_multiplier, defense_multiplier, item_multiplier FROM difficulty WHERE lap = ?", (lap,))
        diff_record = db.fetchone()
        if diff_record is None:
            # Au-delà du dernier lap défini, on garde la difficulté maximale
            db.execute("SELECT lap, health_multiplier, attack_multiplier, defense_multiplier, item_multiplier FROM difficulty ORDER BY lap DESC LIMIT 1")
            diff_record = db.fetchone()
        if diff_record is None:
            raise ValueError(
                f"Impossible de trouver la difficulté pour le LAP {lap}")
        return cls.from_dict(diff_record)


@dataclass
class Rarity:
    name: str
    drop_rate: float

    def __dict__(self):
        return {
            "name": self.name,
            "drop_rate": self.drop_rate
        }