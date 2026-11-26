from item import Item
from class_models.entities.entity import Entity

class Consumable(Item):

    def __init__(self, name : str, description : str, drop_rate : int, rarity : str, item_type : str, stats : dict[str, int], effect : str ):
        super().__init__(name=name, description=description, drop_rate=drop_rate, rarity=rarity, item_type=item_type, stats=stats)
        self.effect = effect

    def use(self, target : 'Entity'):
        effect_keys = list(self.stats.keys())
        print("effect_keys", effect_keys)
        # pour chaque clef dans les stats de l'objet consommable
        for key in effect_keys:
            # si la clef est "hp", on applique l'effet de soin
            if key == "hp":
                target.heal(self.stats[key])
                print(f"{target.name} a été soigné de {self.stats[key]} points de vie. HP actuel : {target.hp}/{target.max_hp}")
            

# item1 = Consumable(name="Potion de soin", description="Une potion qui restaure 50 points de vie.", drop_rate=0.7, rarity="commune", item_type="consommable", stats={"hp": 50}, effect="heal")

# print("item1", item1)
# item1.use(target=Entity(name="Gobelin", hp=100, max_hp=160, attack=10, defense=5))
