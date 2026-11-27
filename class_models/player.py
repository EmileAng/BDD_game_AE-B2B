
from class_models.affichage import Affichage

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
        character_list = db['characters']
        # afficher l'écran de selection des persos
        Affichage.
        # récupérer l'index renvoyé
        # self.pick_character(index)
        pass

    def pick_character(self, game : 'Game', index : int, ):
        # ajouter le personnage à la team
        self.team.append[game.mongoclient[index]]
        

    def is_team_alive(self):
        character : Character
        for character in self.team :
            if character.is_alive():
                return True

    def check_inventory(self):
        return self.inventory

            





