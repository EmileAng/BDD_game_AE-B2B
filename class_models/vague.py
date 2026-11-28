from class_models.entities.enemy import Enemy
from class_models.player import Player
import math


class Vague():
    def __init__(self, vague_actuelle : int, monsters : list, vague : list):

        self.vague_actuelle = vague_actuelle
        self.monsters = monsters
        self.vague = vague
    
    def pick_enemies(self):
        pass
        # pour chaque enemy dans la liste d'enemies
        # for enemy 
            #si start_number <= index <=end_number
            # ajouter l'ennemi à la team 
        # retourner la team d'ennemis
        
        '''usable_monsters = []
        # pour chaque monstre chaque monstre dans la liste
        for index, monster in  enumerate(vague.monsters):
        # vérifier que le monstre est dans la range de ceux choisissables
            if index >= vague.vague_actuelle:
        # créer une liste random des monstres choisissables
                usable_monsters.append(monster)
        # renvoyer la liste  '''
        # return usable_monsters

    
    def play_vague(self, player : Player):
        self.monsters
        

    def get_difficulty(self):
        # renvoyer le lap par rapport au score nombre de (vagues)
        lap = math.floor(self.vague_actuelle/10)+1


    

    


