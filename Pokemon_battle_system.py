import random

class Pokemon:
    def __init__(self,name,hp,attack_power,defense,energy=100):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power
        self.defense = defense
        self.energy = energy

    def attack(self,opponent):
        
        if not self.is_alive():
            print(f"{self.name} cannot attack!")
            return

        if not opponent.is_alive():
            print(f"{opponent.name} has already fainted!")
            return

        if self.energy < 10:
            print("Not enough energy!")
            return

        self.energy -= 10

        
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

    def show_status(self):
        print(f"Name: {self.name}")
        print(f"HP: {self.hp}")
        print(f"Energy: {self.energy}")

    def is_alive(self):
        return self.hp > 0

    def restore_energy(self, amount):

        self.energy = max(0, min(self.energy + amount, 100))
        print(f"{self.name} restored energy. Current energy: {self.energy}")


class Pikachu(Pokemon):
    special_damage = 60
    
    def special_attack(self,opponent):

        if not self.is_alive():
            print(f"{self.name} cannot attack!")
            return

        if not opponent.is_alive():
            print(f"{opponent.name} has already fainted!")
            return

        if self.energy < 30:
            print("Not enough energy!")
            return

        self.energy -= 30
        
        print(f"{self.name} uses Thunderbolt!")
        print(f"{self.name} attacks {opponent.name} for {self.special_damage} damage!")
        opponent.take_damage(self.special_damage)


class Charizard(Pokemon):
    special_damage = 75
    def special_attack(self,opponent):
        if not self.is_alive():
            print(f"{self.name} cannot attack!")
            return

        if not opponent.is_alive():
            print(f"{opponent.name} has already fainted!")
            return

        if self.energy < 30:
            print("Not enough energy!")
            return

        self.energy -= 30

        print(f"{self.name} uses Flamethrower!")
        print(f"{self.name} attacks {opponent.name} for {self.special_damage} damage!")
        opponent.take_damage(self.special_damage)

class Blastoise(Pokemon):
    
    special_damage = 65
    def special_attack(self,opponent):
        if not self.is_alive():
            print(f"{self.name} cannot attack!")
            return

        if not opponent.is_alive():
            print(f"{opponent.name} has already fainted!")
            return

        if self.energy < 30:
            print("Not enough energy!")
            return

        self.energy -= 30



        print(f"{self.name} uses Hydro Pump!")
        print(f"{self.name} attacks {opponent.name} for {self.special_damage} damage!")
        opponent.take_damage(self.special_damage)


pikachu = Pikachu("Pikachu", 100, 40, 10)

charizard = Charizard("Charizard", 150, 50, 20)

pikachu.special_attack(charizard)

print("Pikachu HP:", pikachu.hp)
print("Pikachu Energy:", pikachu.energy)
print("Charizard HP:", charizard.hp)

charizard.show_status()
        