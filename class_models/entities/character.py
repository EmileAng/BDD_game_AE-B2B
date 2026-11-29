from class_models.entities.enemy import Enemy
from class_models.entities.entity import Entity
from class_models.item import Item
from class_models.player import Player
from class_models.equipable import Equipable
from class_models.affichage import Affichage
import vues

class Character(Entity):
    def __init__(self, _id, name : str, hp : int, max_hp: int, attack : int, defense : int, equipement :list[Equipable]=[]):

        super().__init__(_id=_id, name=name, hp = hp, max_hp = max_hp, attack = attack, defense = defense)
        self.equipements = equipement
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
        calculated_defense = self._defense
        # print("je suis calculated_defense", calculated_defense)
        for item in self.equipements:
            calculated_defense += item.stats.get("defense", 0)
        return calculated_defense
        
    @defense.setter
    def defense(self, value: int):
        # print("je suis le setter de defense", value)
        self._defense = value
    
    def get_equipment(self, item : Item):
        if item.item_type == "casque" or item.item_type == "bouclier" or item.item_type == "cape" or item.item_type == "bottes" :
            return True
                
    def equipe_item(self, item :Item, target_index : int, player : Player):
        # si le slot est disponible, on équipe l'objet
        print(f'personnages et equipements: {self.name} - {self.equipements}')
        if self.is_slot_available(item.item_type):
            print(f"joueur ciblé {player.team[target_index].name}")
            player.team[target_index].equipements.append(item)
            player.inventory.remove(item)
            print(f"{player.team[target_index].name} a équipé {item.name}.")
            for character in player.team:
                print(f"{character.name} - {character.equipements}")
        # sinon on remplace l'objet existant par le nouvel objet
        else:
            for equiped_item in player.team[target_index].equipements:
                if equiped_item.item_type == item.item_type:
                    equiped = equiped_item
                    # on retire l'objet équipé de la liste d'équipements
                    player.team[target_index].equipements.remove(equiped)
                    # on ajoute le nouvel objet à la liste d'équipements et on le retire de l'inventaire
                    player.team[target_index].equipements.append(item)
                    player.inventory.remove(item)
                    # on ajoute l'ancien objet à l'inventaire du joueur
                    player.inventory.append(equiped)
                    print(f"{player.team[target_index].name} a équipé {item.name} et a remplacé {equiped.name}. {equiped.name} a été ajouté à l'inventaire de {player.name}.")

                
                
                
        
    def unequipe_item(self, item : Item, player : Player):
        # on ajoute item à l'inventaire
        player.inventory.append(item)
        # on supprime item de la liste d'équipements
        self.equipements.remove(item)
        print(f"{self.name} a déséquipé {item.name}. {item.name} a été ajouté à l'inventaire de {player.name}.")

    def is_slot_available(self, slot : str):
        for item in self.equipements:
            if item.item_type == slot:
                print("slot non disponible")
                return False
        return True

    def project_damage(self, target : 'Entity'):
        projection = self.attack - target.defense
        if projection < 1 :
            return "attaque inéfficace"
        return f"-{projection} HP"

    def play_turn(self, team : list['Character'], enemy_team :list[Enemy], player : Player, rarity_list:list):
        index = Affichage.display_vue(vues.VueTourJoueur(team, self, enemy_team), len(team))
        print(index)
        # si index 0 attaque
        if index == 0:
            # vue attaque
            choosen_option_index = Affichage.display_vue(vues.VueChoixCible(team, self, enemy_team), len(enemy_team))
            event =self.use_attack(enemy_team[choosen_option_index])
            if enemy_team[choosen_option_index].hp == 0:
                enemy_team[choosen_option_index].drop_loot(player, rarity_list)
                enemy_team.pop(choosen_option_index)
            Affichage.display_vue(vues.VueInfoTour(team, event, enemy_team))
        # si index 1, vue inventaire    
        if index == 1:
            # vue inventaire
            choosen_item_index = Affichage.display_vue(vues.VueInventaire(player.inventory, team), len(player.inventory))
            # si equipement, on peut l'équiper
            choosen_target_index = Affichage.display_vue(vues.VueSelectionCibleObjet(player.inventory[choosen_item_index], team), len(team))
            if self.get_equipment(player.inventory[choosen_item_index]):
                self.equipe_item(item=player.inventory[choosen_item_index], target_index=choosen_target_index, player=player)
                # self.play_turn(team, enemy_team, player)

            # si consommable, on peut l'utiliser
        # si index 2 pass







# p1 = Player(name="Player1")
# p1.inventory.append(Item(name="Casque en fer", description=" un casque en fer", drop_rate= 5, rarity="commune", item_type="casque",stats={"defense": 4}))
# c1 = Character(name="Character1", hp=100, max_hp=100, attack=10, defense=5)
# c1.equipements.append(Item(name="Casque en rouille", description=" un casque en fer", drop_rate= 5, rarity="commune", item_type="casque",stats={"defense": 4}))
# m1 = ...


# print("équipements dans l'inventaire départ :")
# for item in p1.inventory:
#     print(item.name, item.type, item.stats)

# print("équipements du personnage :")
# for item in c1.equipements:
#     print(item.name, item.type, item.stats)

# c1.unequipe_item(item=c1.equipements[0], player=p1)
# # c1.equipe_item(item=p1.inventory[0], player=p1)
# print("équipements dans l'inventaire fin :")
# for item in p1.inventory:
#     print(item.name, item.type, item.stats)

# print("équipements du personnage :")
# for item in c1.equipements:
#     print(item.name, item.type, item.stats)

# # c1.unequipe_item(item=c1.equipements[0], player=p1)

# print(c1)


        
        


    
    
        



