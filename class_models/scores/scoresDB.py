class ScoreDB:
    def __init__(self, player_name: str = None, score: int = None):
        self.player_name = player_name
        self.score = score

    def __str__(self):
        return f"player_name :{self.player_name} | score={self.score}"

    def __dict__(self):
        return {
            "player_name": self.player_name,
            "score": self.score
        }