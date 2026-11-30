class Score:
    def __init__(self,_id = None, player_name: str = None, score: int = None):
        self._id = _id
        self.player_name = player_name
        self.score = score

    def __str__(self):
        return f"player_name :{self.player_name} | score={self.score}"

    def __dict__(self):
        return {
            "_id": self._id,
            "player_name": self.player_name,
            "score": self.score
        }