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
        
    

        
    def create_team(self):
        pass

    def pick_character(self):
        pass #retourne un character

    def is_team_alive(self):
        character : Character
        for character in self.team :
            if character.is_alive():
                return True

    def check_inventory(self):
        return self.inventory

            





