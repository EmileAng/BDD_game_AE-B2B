class Item():

    def __init__(self, name : str, description : str, drop_rate : int, rarity : str, item_type : str, stats : dict[str, int]):
        self.name = name
        self.description = description
        self.drop_rate = drop_rate
        self.rarity = rarity
        self.type = item_type
        self.stats = stats
    
    def __str__(self):
            return (f"{self.name} | Effets : {self.stats}   Rareté : {self.rarity}" )
    