from entity import Entity

class Character(Entity):

    def __init__(self, name : str, hp : int, max_hp : int, attack : int, defense : int):

        super().__init__(name=name, hp = hp, max_hp = max_hp, attack = attack, defense = defense)
        self.inventory = []
