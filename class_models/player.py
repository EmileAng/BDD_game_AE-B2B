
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
        character_list = []
        for character in found_character_list:
            character_list.append(character)
        # tant que la team n'est pas complète
        while len(self.team) < 3:
        # afficher l'écran de selection des persos
            index = Affichage.display_vue(VueSelectionEquipe(self.team, character_list),len(character_list))
            self.pick_character(index, character_list)
        self.team = self.convert_team_to_class(self.team)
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
            converted_team.append(Character(**character_data))
        return converted_team
        

    def is_team_alive(self):
        character : Character
        for character in self.team :
            if character.is_alive():
                return True

    def check_inventory(self):
        return self.inventory

            





