class Item():

    def __init__(self, name : str, description : str, drop_rate : float, rarity : str, item_type : str, stats : dict[str, int]):
        self.name = name
        self.description = description
        self.drop_rate = drop_rate
        self.rarity = rarity
        self.item_type = item_type
        self.stats = stats
        self.attack = stats.get("attack", 0)
        self.defense = stats.get("defense", 0)
    
    def __str__(self):
            return (f"{self.name} | Effets : ATK : +{self.attack} DEF : +{self.defense}   Rareté : {self.rarity}" )
    