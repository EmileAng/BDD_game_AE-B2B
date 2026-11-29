import random

from class_models.affichage import Affichage
import vues

class Entity():

    def __init__(self, _id, name : str, hp : int, max_hp: int, attack : int, defense : int):
        self._id = _id
        self.name = name
        self.hp = hp
        self.max_hp = hp
        self.attack = attack
        self.defense = defense
        
        
    def __str__(self):
                return (f"{self.name} | HP : {self.hp}/{self.max_hp}    ATK : {self.attack}    DEF : {self.defense}")
    
    def is_alive(self):
        if self.hp > 0 :
            return True

    def take_damage(self, amount: int):
        self.hp -= amount
        if self.hp <= 0:
            self.hp = 0


    def heal(self, amount):
        # vérifier si le soin dépasse le maximum de points de vie
        if self.hp + amount > self.max_hp:
            self.hp = self.max_hp
        else:
            self.hp += amount

    def use_attack(self, target : 'Entity'):
        damage = self.attack - target.defense
        if damage <= 0:
            damage = 1
        target.take_damage(damage)
        if target.hp == 0:
            return f"{self.name} inflige {damage} points de dégâts à {target.name}. {target.name} est vaincu."
                
        return f"{self.name} inflige {damage} points de dégâts à {target.name}."

    def play_turn(self, targets : list['Entity'], attackers : list['Entity']):
        # pour chaque agresseur
        if self.is_alive():
            # choisir une cible vivante au hasard
            living_targets = [target for target in targets if target.is_alive()]
            if living_targets:
                range_targets = (len(living_targets)-1)
                target_choice = random.randint(0,range_targets)
                target = living_targets[target_choice]
                event = self.use_attack(target)
                Affichage.display_vue(vues.VueInfoTour(targets, event, attackers))

  