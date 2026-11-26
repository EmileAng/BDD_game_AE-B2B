from class_models.entities.entity import Entity
from class_models.item import Item
from class_models.player import Player



class Character(Entity):

    def __init__(self, name : str, hp : int, max_hp : int, attack : int, defense : int):

        super().__init__(name=name, hp = hp, max_hp = max_hp, attack = attack, defense = defense)
        self.equipements = []
        print(self.name)
        self._attack = attack
        self._defense = defense

    @property
    def attack(self):
        calculated_attack = self._attack
        for item in self.equipements:
            calculated_attack += item.stats.get("attack", 0)
            print(calculated_attack)
        return calculated_attack
    
    @attack.setter
    def attack(self, value: int):
        self._attack = value

    @property
    def defense(self):
        calculated_defense = super().defense
        for item in self.equipements:
            calculated_defense += item.stats.get("defense", 0)
        return calculated_defense
        
    @defense.setter
    def defense(self, value: int):
        self._defense = value
    
    def get_equipment(self, item : Item):
        if item.type == "casque" or item.type == "bouclier" or item.type == "cape" or item.type == "bottes" :
            return True
                
    def equipe_item(self, item :Item, player : Player):
        # si le slot est disponible, on équipe l'objet
        if self.is_slot_available(item.type):
            self.equipements.append(item)
            print(f"{self.name} a équipé {item.name}.")
        # sinon on remplace l'objet existant par le nouvel objet
        else:
            for equiped_item in self.equipements:
                if equiped_item.type == item.type:
                    equiped = equiped_item
                    # on retire l'objet équipé de la liste d'équipements
                    self.equipements.remove(equiped)
                    # on ajoute le nouvel objet à la liste d'équipements
                    self.equipements.append(item)
                    # on ajoute l'ancien objet à l'inventaire du joueur
                    player.inventory.append(equiped)
            print(f"{self.name} a équipé {item.name} et a remplacé {item.name}. {item.name} a été ajouté à l'inventaire de {player.name}.")

                
                    

                
        
    def unequipe_item(self, item):
        self.equipements.remove(item)

    def is_slot_available(self, slot : str):
        for item in self.equipements:
            if item.type == slot:
                return False

    
        

p1 = Player(name="Player1")
p1.inventory.append(Item(name="Casque en fer", description=" un casque en fer", drop_rate= 5, rarity="commune", item_type="casque",stats={"defense": 4}))
c1 = Character(name="Character1", hp=100, max_hp=100, attack=10, defense=5)

c1.equipe_item(item=p1.inventory[0], player=p1)
        
        


    
    
        



