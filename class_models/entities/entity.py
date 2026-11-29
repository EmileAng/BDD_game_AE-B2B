class Entity():

    def __init__(self, _id, name : str, hp : int, max_hp: int, attack : int, defense : int):
        self._id = _id
        self.name = name
        self.hp = hp
        self.max_hp = hp
        self.attack = attack
        self.defense = defense
        self.team = []
        
    def __str__(self):
                return (f"{self.name} | HP : {self.hp}/{self.max_hp}    ATK : {self.attack}    DEF : {self.defense}")
    
    def is_alive(self):
        if self.hp > 0 :
            return True

    def take_damage(self, amount: int):
        self.hp -= amount
        if self.hp <= 0:
            self.hp = 0

    def heal(self, amount):
        # vérifier si le soin dépasse le maximum de points de vie
        if self.hp + amount > self.max_hp:
            self.hp = self.max_hp
        else:
            self.hp += amount

    def use_attack(self, target : 'Entity'):
        damage = self.attack - target.defense
        if damage > 0:
            target.take_damage(damage)

    def play_turn():
        pass
    
  