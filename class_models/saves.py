class Save:
    def __init__(self, _id, player_name: str,  score : int, equipe = list, monsters = list, inventaire = list):
        self._id = _id
        self.player_name = player_name
        self.score = score
        self.equipe = equipe
        self.monsters = monsters
        self.inventaire = inventaire

