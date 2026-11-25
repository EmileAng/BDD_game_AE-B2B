

class Entity():

    def __init__(self, name : str, hp : int, max_hp : int, attack : int, defense : int):

        self.name = name
        self.hp = hp
        self.max_hp = max_hp
        self.attack = attack
        self.defense = defense

    def is_alive(self):
        if self.hp > 0 :
            return True

    def take_damage(self, amount: int):
        self.hp -= amount

    def heal(self, amount):
        self.hp += amount

    def attack(self, target :Entity):
        pass
