from class_models.player import Player
from class_models.vague import Vague
from class_models.entities.enemy import Enemy
from pymongo import MongoClient

class Game():
    def __init__(self, player : Player, mongoclient : MongoClient, vague):
        self.player = player
        self.mongoclient = mongoclient['game_db']
        self.vague = vague


    def save_game(self):
        pass

    def load_game(self):
        pass

    def launch_game(self):
        # créer la team
        print("création de la team")
        self.player.create_team(self.mongoclient)
        print("team créée")
        vague_actuelle = 0
        # récupérer la liste des monstres
        all_monsters_list = self.mongoclient['monsters']
        vague_list = self.mongoclient['vague']
        # tant que la team est en vie
        print('début boucle infinie')
        while self.player.is_team_alive():
            vague_actuelle += 1
            vague = Vague(vague_actuelle, all_monsters_list, vague_list)
            # composer la team d'ennemis
            enemy_team = vague.pick_enemies() # en réflexion
            # jouer la vague
            self.vague.play_vague()
            # incrémenter vague
            
    def convert_to_monster(self, liste_monstres):
        pass
    
    def convert_to_character(self):
        # récupérer la liste des persos depuis la db
        db_character_object  = self.mongoclient['characters']
        # pour chaque perso dans la liste
        character_list = db_character_object.find()
        for character in character_list :
            # convertir en perso
            converted_character = Enemy(character['name'])
            # l'ajouter à une la liste convertie
        # retourner la liste convertie


    def show_leaderboard(self):
        pass

    def exit(self):
        print("Merci d'avoir joué !")



