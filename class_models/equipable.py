from class_models.item import Item


class Equipable(Item):
    def __init__(self, name, description, drop_rate, rarity, item_type, stats):
        super().__init__(name, description, drop_rate, rarity, item_type, stats)