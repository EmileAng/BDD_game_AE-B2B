from class_models.item import Item
from class_models.player import Player
from class_models.vague import Vague
from class_models.entities.enemy import Enemy
from pymongo import MongoClient
from class_models.affichage import Affichage
import vues
import utils

class Game():
    def __init__(self, player : Player = None, mongoclient : MongoClient = None, vague = 0):
        self.player = player
        self.mongoclient = mongoclient['game_db']
        self.vague = vague


    def save_game(self):
        pass

    def load_game(self):
        pass

    def launch_game(self):
        
        pseudo = input("Entrez votre pseudo : ")
        self.player = Player(name=pseudo, team=[], inventory=[])
        self.player.inventory.append(Item(name="Casque en fer", description=" un casque en fer", drop_rate= 5, rarity="commune", item_type="casque",stats={"defense": 4}))
        self.player.inventory.append(Item(name="Casque en bronze", description=" un casque en bronze", drop_rate= 5, rarity="commune", item_type="casque",stats={"defense": 15}))

        # créer la team
        print("création de la team")
        self.player.create_team(self.mongoclient)
        print("team créée")
        rarity_list = self.mongoclient['rarities']
        rarity_list = utils.convert_to_list(rarity_list.find())
        print("Retrieved rarity list:", rarity_list)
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
                        character.play_turn(self.player.team, enemy_team, self.player, rarity_list)
                # tour ennemi
                for enemy in enemy_team:
                    enemy.play_turn(self.player.team, enemy_team)
        index = Affichage.display_vue(vues.VueGameOver(), 2)
        print("Game over, index selected:", index)
        print(f'Vague atteinte: {self.vague}')
        self.save_game()
        if index == 0:
            self.launch_game()
        if index == 1:
            pass

    def save_game(self):
        from class_models.scores.scoresDB import ScoreDB
        saved_score = ScoreDB(player_name=self.player.name, score=self.vague)
        saves_collection = self.mongoclient['scores']
        saves_collection.insert_one(saved_score.__dict__())


    def load_game(self):
        from class_models.saves import Save
        saves = self.mongoclient['saves']
        saves = utils.convert_to_list(saves.find())
        converted_save_list = []
        for save in saves:
            converted_save_list.append(Save(**save))
        print("Converted save list:", converted_save_list)
        index = Affichage.display_vue(vues.VueChargerSauvegarde(converted_save_list), len(converted_save_list))
    
    def show_leaderboard(self):
        from class_models.scores.scores import Score
        scores = self.mongoclient['scores']
        scores = utils.convert_to_list(scores.find())
        converted_score_list = []
        for score in scores:
            converted_score_list.append(Score(**score))
        Affichage.display_vue(vues.VueLeaderboard(converted_score_list), 1)
        index = Affichage.display_vue(vues.VueEcranTitre(),4)
        if index == 0:
            self.launch_game()
        if index == 1:
            self.load_game()
        if index == 2:
            self.show_leaderboard()
        if index == 3:
            self.exit()

    def exit(self):
        Affichage.display_vue(vues.VueQuitter()) 



