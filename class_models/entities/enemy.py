from class_models.entities.entity import Entity
from class_models.item import Item


class Enemy(Entity):

    def __init__(self, _id, name : str, hp : int, max_hp : int, defense : int, attack : int, dropables : list['Item']):
        super().__init__(_id=_id, name=name, hp = hp, max_hp = max_hp, attack = attack, defense = defense)
        self.dropables = dropables

    def drop_loot(self):
        return self.dropables


    def play_turn(self):
        pass 