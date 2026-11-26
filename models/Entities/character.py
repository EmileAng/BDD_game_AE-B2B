from entity import Entity
from item import Item
class Character(Entity):

    def __init__(self, name : str, hp : int, max_hp : int, attack : int, defense : int):

        super().__init__(name=name, hp = hp, max_hp = max_hp, attack = attack, defense = defense)
        self.equipements = []

    @property
    def attack(self):
        _attack = super().attack
        for item in self.equipements:
            self._attack += item.stats.get("attack", 0)
        return _attack

    @property
    def defense(self):
        _defense = super().defense
        for item in self.equipements:
            self._defense += item.stats.get("defense", 0)
        return _defense
    
    def get_equipment(self, inventaire : list):
        for item in inventaire:
            if item.type == "armure" or item.type == "arme" 

    def equipe_item(self, item :Item.type('equipable')):
        self.equipements.append(item)

    def unequipe_item(self, item):
        self.equipements.remove(item)

    def is_slot_available(self, slot : str):
        for item in self.equipements:
            if item.type == slot:
                return False

    
        



    
        
        


    
    
        



