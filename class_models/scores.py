class Score:
    def __init__(self, _id, player_name: str, score: int):
        self._id = _id
        self.player_name = player_name
        self.score = score

    def __str__(self):
        return f"player_name :{self.player_name} | score={self.score}"