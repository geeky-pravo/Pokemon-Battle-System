import random

class Pokemon:
    def __init__(self,name,hp,attack_power,defense,energy=100):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power
        self.defense = defense
        self.energy = energy

    def attack(self,opponent):

        if self.energy < 10:
            print("Not enough energy!")
            return

        self.energy -= 10
        
        if self.hp <= 0:
            print(f"{self.name} cannot attack!")
            return

        if opponent.hp <= 0:
            print(f"{opponent.name} has already fainted!")
            return

        
        damage = max(0,self.attack_power - opponent.defense)

        if random.randint(1,100) <= 20:
            damage *= 2
            print("Critical hit!")
    
        print(f"{self.name} attacks {opponent.name} for {damage} damage!")        

        opponent.take_damage(damage)
        
    def take_damage(self,damage):
        self.hp -= damage
        if self.hp <= 0:
            self.hp = 0
            print(f"{self.name} has fainted!")

    def special_attack(self,opponent):
        pass


class Pikachu(Pokemon):
    special_damage = 60
    
    def special_attack(self,opponent):
        if self.hp <= 0:
            print(f"{self.name} cannot attack!")
            return

        if opponent.hp <= 0:
            print(f"{opponent.name} has already fainted!")
            return
        
        print(f"{self.name} uses Thunderbolt!")
        print(f"{self.name} attacks {opponent.name} for {self.special_damage} damage!")
        opponent.take_damage(self.special_damage)


class Charizard(Pokemon):
    special_damage = 75
    def special_attack(self,opponent):
        if self.hp <= 0:
            print(f'{self.name} cannot attack!')
            return

        if opponent.hp <= 0:
            print(f"{opponent.name} has already fainted!")
            return

        print(f"{self.name} uses Flamethrower!")
        print(f"{self.name} attacks {opponent.name} for {self.special_damage} damage!")
        opponent.take_damage(self.special_damage)

class Blastoise(Pokemon):
    
    special_damage = 65
    def special_attack(self,opponent):
        if self.hp <= 0:
            print(f"{self.name} cannot attack!")
            return

        if opponent.hp <= 0:
            print(f"{opponent.name} has already fainted!")
            return
        print(f"{self.name} uses Hydro Pump!")
        print(f"{self.name} attacks {opponent.name} for {self.special_damage} damage!")
        opponent.take_damage(self.special_damage)


pikachu = Pikachu("Pikachu", 100, 40, 10)
charizard = Charizard("Charizard", 150, 50, 20)
blastoise = blastoise("Blastoise", 150, 50, 20)

pikachu.attack(charizard)
charizard.attack(pikachu)
blastoise.attack(pikachu)

pokemon_list = [pikachu, charizard, blastoise]
for pokemon in pokemon_list:
    pokemon.special_attack(None)

            