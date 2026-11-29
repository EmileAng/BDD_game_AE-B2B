from class_models.player import Player
from class_models.vague import Vague
from class_models.entities.enemy import Enemy
from pymongo import MongoClient
import utils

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
        item_list = self.mongoclient['items']
        item_list = utils.convert_to_list(item_list.find())
        vague_list = self.mongoclient['vagues']
        vague_list = utils.convert_to_list(vague_list.find())
        # récupérer la liste des monstres
        all_monsters_list = self.mongoclient['monsters']
        all_monsters_list = utils.convert_to_list(all_monsters_list.find())
        print("Retrieved all monsters list:", all_monsters_list)
        # tant que la team est en vie
        print('début boucle infinie')
        while self.player.is_team_alive():
            self.vague += 1
            vague = Vague(self.vague, all_monsters_list, vague_list)
            # composer la team d'ennemis
            enemy_team = vague.pick_enemies(all_monsters_list)
            # Tant que la vague n'est pas terminée
            while any(enemy.is_alive() for enemy in enemy_team) and self.player.is_team_alive():
                # tour joueur
                for character in self.player.team:
                    if character.is_alive():
                        character.play_turn(self.player.team, enemy_team, self.player)
                # tour ennemi
                for enemy in enemy_team:
                    
                    enemy.play_turn(self.player.team, enemy_team)


    def show_leaderboard(self):
        pass

    def exit(self):
        print("Merci d'avoir joué !")



