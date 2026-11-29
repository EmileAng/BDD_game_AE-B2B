from class_models.entities.entity import Entity
from class_models.item import Item
from class_models.player import Player 
import random


class Enemy(Entity):

    def __init__(self, _id, name : str, hp : int, max_hp : int, defense : int, attack : int, dropables : list['Item']):
        super().__init__(_id=_id, name=name, hp = hp, max_hp = max_hp, attack = attack, defense = defense)
        self.dropables = dropables

    def drop_loot(self, player : Player, rarity :list(dict[str, float])):
        for item in self.dropables:
            print(f"Vérification du drop pour {item.name}")
            print( item.drop_rate)
            probability = item.drop_rate*100
            if random.randint(1, 100) <= probability:
                print(f"L'ennemi a laissé tomber {item.name}")
                player.inventory.append(item)
        # drop si probabilité réussie
            

