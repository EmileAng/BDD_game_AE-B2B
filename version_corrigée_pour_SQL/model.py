"""Couche d'accès aux données MongoDB (DTO + requêtes).

Les classes de ce fichier représentent les documents stockés en base.
Les classes de jeu (game_classes.py) sont construites à partir de ces DTO.
"""
from dataclasses import dataclass
from typing import Dict, List, Any, Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from game_classes import Enemy, Equipable, Consumable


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
            name=data[0],
            hp=data[1],
            defense=data[2],
            attack=data[3]
        )

    @classmethod
    def find_by_name(cls, db, name: str) -> Optional["CharacterDB"]:
        db.execute("""SELECT name, hp, defense, attack FROM characters WHERE name = ?""", (name,))
        result = db.fetchone()
        print(f"fetch result: {result}")
        return cls.from_dict(result) if result else None

    @classmethod
    def find_all(cls, db) -> List["CharacterDB"]:
        return [cls.from_dict(result) for result in db["characters"].find()]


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
        result = db["monsters"].find_one({"name": name})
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
        print(f"Data received for from_dict: {data}")
        return cls(
            player_name=data[0],
            score=data[1] or 0,
            vague_actuelle=data[2] or 1,
            equipe=[CharacterSaveDB.from_dict(db, char)
                    for char in data.get("equipe", [])],
            monsters=[MonsterSaveDB.from_dict(mon)
                      for mon in data.get("monsters", [])],
            inventaire=[Item.get_from_name(db, item_name)
                        for item_name in data.get("inventaire", [])]
        )

    @classmethod
    def find_all(cls, db) -> List["SaveDB"]:
        print(f"Fetching all saves from SQL")
        db.execute("""SELECT saves.id, saves.player_name, saves.score, saves.vague_actuelle,
        characters_save.name, characters_save.hp,
        equipement_save.name,
        monstre_save.name, monstre_save.hp,
        item_save.name
        FROM saves
        JOIN equipe_joueur_save
        ON saves.id_equipe = equipe_joueur_save.id
        JOIN characters_save
        ON equipe_joueur_save.id_character_save = characters_save.id
        JOIN character_equipement_save
        ON characters_save.id_equipements = character_equipement_save.id
        JOIN equipement_save
        ON character_equipement_save.id_equipement_save = equipement_save.id
        JOIN monstre_save
        ON saves.id_monstres = monstre_save.id
        JOIN item_save
        ON saves.id_inventaire = item_save.id
        """)
        result = db.fetchall()
        dict_result = []
        print(f"Initial dict_result: {dict_result}")
        for i, data in enumerate(result):
            # si l'id n'existe pas, on créé en entier la structure de la save
            if not any(d["id"] == data[0] for d in dict_result):
                dict_result.append({
                    "id": data[0],
                    "player_name": data[1],
                    "score": data[2] or 0,
                    "vague_actuelle": data[3] or 1,
                    "equipe": [{"name": data[4], "hp": data[5], "equipement": [{"name": data[6]}]}],
                    "monsters": [{"name": data[7], "hp": data[8]}],
                    "inventaire": [{"name": data[9]}]
                })
            # si l'id existe déjà dans dict_result, on ajoute les informations supplémentaires
            else:
                if any(d["id"] == data[0] for d in dict_result):
                    d = next(d for d in dict_result if d["id"] == data[0])
                    d["equipe"].append({"name": data[4], "hp": data[5], "equipement": [{"name": data[6]}]})
                    d["monsters"].append({"name": data[7], "hp": data[8]})
                    d["inventaire"].append({"name": data[9]})

        # print(f"\n\nFinal dict_result: {dict_result}\n\n")
        # print(f"dict_result[0]: {dict_result[0]}")
        print(f"Final dict_result: {dict_result}")
        for result in dict_result:
        # return [cls.from_dict(db, dict_result)]
            print(f"\nResult: {result}\n")
        return dict_result
        #         for result in dict_result]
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
            name=data[0],
            item_type=data[1],
            rarity=data[2],
            effect={data[3]: data[4]},
            consumable=data[5]
        )

    @classmethod
    def get_drop_rate(cls, db, rarity: str) -> float:
        db.execute("""SELECT rarities.drop_rate FROM rarities WHERE name = ? """, (rarity,))
        rarity_record = db.fetchone()
        print(f"Rarity record fetched from SQL: {rarity_record}")
        if rarity_record is None:
            raise ValueError(f"Rareté inconnue : {rarity}")
        return float(rarity_record[0])

    @classmethod
    def get_from_name(cls, db, name: str) -> "Item":
        print(f"Fetching item from SQL with name: {name}")
        db.execute("""SELECT items.name, items.item_type, items.rarity, effects.name, effects.value, items.consumable
        FROM items
        JOIN item_effect 
        ON items.id_effects = item_effect.id
        JOIN effects
        ON item_effect.id_effect = effects.id
        WHERE items.name = ?""", (name,))
        item_data = db.fetchone()
        print(f"Item data fetched from SQL: {item_data}")
        if item_data is None:
            raise ValueError(f"Item inconnu : {name}")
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
    def get_wave(cls, db, vague_bornee: int) -> Dict[str, Any]:
        db.execute("""SELECT monsters.name, monsters.hp, monsters.attack, monsters.defense, dropables.name
        FROM waves
        JOIN wave_monster 
        ON waves.id = wave_monster.id_wave
        JOIN monsters 
        ON wave_monster.id_monster = monsters.id
        JOIN dropables
        ON monsters.id_dropables = dropables.id
        WHERE start_number <=  ? AND end_number >= ?""", (vague_bornee, vague_bornee))
        wave = db.fetchall()
        monsters_dict = {"monsters": []}
        print(f"Wave fetched from DB: {wave}")
        if wave is None:
            raise ValueError(f"Aucune vague trouvée pour le numéro {vague_bornee}")
        for mon in wave:
            print(f"monster: {mon}")
            monsters_dict["monsters"].append({
            "name": mon[0],
            "hp": mon[1],
            "attack": mon[2],
            "defense": mon[3],
            "dropable": [mon[4]]
        })
        print(f"Monsters dict: {monsters_dict}")
        return monsters_dict

    @classmethod
    def get_enemies(cls, db, vague_bornee: int, lap: int) -> List["Enemy"]:
        wave = cls.get_wave(db, vague_bornee)
        difficulty = Difficulty.get_difficulty(db, lap)
        possible_monsters = [MonsterDB.from_dict(db, mon)
                             for mon in wave.get("monsters", [])]
        return [mon.to_enemy(db, difficulty) for mon in possible_monsters]

    @classmethod
    def _get_max_wave(cls, db) -> int:
        # trouver la vague avec le plus grand numéro de fin pour déterminer le nombre maximum de vagues
        db.execute("SELECT MAX(end_number) FROM waves")
        max_wave_record = db.fetchone()
        if max_wave_record is None:
            raise ValueError(
                "Impossible de déterminer le nombre maximum de vagues")
        return int(max_wave_record[0])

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
        lap, health_multiplier, attack_multiplier, defense_multiplier, item_multiplier = data
        return cls(
            lap=lap,
            health_multiplier=health_multiplier,
            attack_multiplier=attack_multiplier,
            defense_multiplier=defense_multiplier,
            item_multiplier=item_multiplier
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
