from class_models.entities.enemy import Enemy
from class_models.player import Player
import math


class Vague():
    def __init__(self, vague_actuelle : int, monsters : list, vague : list):

        self.vague_actuelle = vague_actuelle
        self.monsters = monsters
        self.vague = vague
    
    def pick_enemies(self, all_monsters_list):
        ennemy_team = []
        # pour chaque enemy dans la liste d'enemies
        print("Picking enemies for vague:", self.vague)
        all_monsters_list = Player.convert_enemy_to_class(self, all_monsters_list)
        needed_monsters_name = []
        for data in self.vague:
            print(f"\nstart number {data['start_number']} end number {data['end_number']}")
            if data['start_number'] <= self.vague_actuelle <= data['end_number']:
                # récupérer le nom des monstres
                for monster in data['monsters']:
                    needed_monsters_name.append(monster['name'])
                print("\nNeeded monsters for this vague:", needed_monsters_name)
        for monster in all_monsters_list:
            if monster.name in needed_monsters_name:
                print("Selected monster:", monster)
                ennemy_team.append(monster)
        return ennemy_team

                


        
        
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


    

    


