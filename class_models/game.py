from class_models.player import Player
import main

class Game():
    def __init__(self, player : Player, mongoclient, vague):
        self.player = player
        self.mongoclient = mongoclient
        self.vague = vague

    def save_game(self):
        pass

    def load_game(self):
        pass

    def launch_game(self):
        self.player.create_team()
        pass # supposition : lancer la boucle de vagues

    def show_leaderboard(self):
        pass

    def exit(self):
        print("Merci d'avoir joué !")