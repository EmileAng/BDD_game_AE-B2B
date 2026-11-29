
from class_models.affichage import Affichage
from vues import VueSelectionEquipe
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from class_models.game import Game
    from class_models.entities.character import Character
    from class_models.entities.entity import Entity
    from class_models.item import Item


class Player():

    def __init__(self, name : str, team : list['Character'], inventory : list['Item']):
        self.name = name
        self.score = 0
        self.team = []
        self.inventory = []
        
    def create_team(self, db):
        # récupérer la liste des persos
        db_character_list = db['characters']
        found_character_list = db_character_list.find()
        print("Found character list:", found_character_list)
        found_character_list = self.convert_team_to_class(found_character_list)
        while len(self.team) < 3:
            index = Affichage.display_vue(VueSelectionEquipe(self.team, found_character_list), len(found_character_list))
            self.pick_character(index, found_character_list)
        print("Team created:", self.team)


    def pick_character(self, index : int, character_list : list['Character']):
        # ajouter le personnage à la team
        choosen_character = character_list[index]
        self.team.append(choosen_character)
        character_list.pop(index)  
       
    def convert_team_to_class(self, team):
        from class_models.entities.character import Character
        converted_team = []
        print("Converting team to class...", team)
        for character_data in team:
            print("Processing character data:", character_data)
            current_hp_data = character_data['hp']
            converted_team.append(Character(**character_data, max_hp = current_hp_data))
        print("Converted team:", converted_team)
        return converted_team

    def convert_enemy_to_class(self, enemy_list : list):
            from class_models.entities.enemy import Enemy
            converted_enemy_team = []
            print("Converting enemy to class...", enemy_list)
            for enemy_data in enemy_list:
                print("Processing enemy data:", enemy_data)
                current_hp_data = enemy_data['hp']
                converted_enemy_team.append(Enemy(**enemy_data, max_hp = current_hp_data))
            print("Converted enemy_team:", converted_enemy_team)
            return converted_enemy_team
    
    def convert_item_to_class(self, item_list : list):
            from class_models.item import Item
            converted_item_list = []
            print("Converting item to class...", item_list)
            for item_data in item_list:
                print("Processing item data:", item_data)
                converted_item_list.append(Item(**item_data))
            print("Converted item list:", converted_item_list)
            return converted_item_list
        

    def is_team_alive(self):
        character : Character
        for character in self.team :
            if character.is_alive():
                return True

    def check_inventory(self):
        return self.inventory

            





