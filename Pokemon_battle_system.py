import random

class Pokemon:
    def __init__(self,name,hp,attack_power,defense,energy=100):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power
        self.defense = defense
        self.energy = energy

    def attack(self,opponent):
        
        if not self.can_attack():
            print("Cannot attack!")
            return False

        if not opponent.is_alive():
            print(f"{opponent.name} has already fainted!")
            return False

        self.energy -= 10

        
        damage = max(0,self.attack_power - opponent.defense)

        if random.randint(1,100) <= 20:
            damage *= 2
            print("Critical hit!")
    
        print(f"{self.name} attacks {opponent.name} for {damage} damage!")        

        opponent.take_damage(damage)
        return True
        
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

    def can_attack(self):
        return self.is_alive() and self.energy >= 10

    def can_special_attack(self):
        return self.is_alive() and self.energy >= 30


class Pikachu(Pokemon):
    special_damage = 60
    
    def special_attack(self,opponent):

        if not self.can_special_attack():
            print("Cannot use special attack!")
            return False

        if not opponent.is_alive():
            print(f"{opponent.name} has already fainted!")
            return False

        

        self.energy -= 30
        
        print(f"{self.name} uses Thunderbolt!")
        print(f"{self.name} attacks {opponent.name} for {self.special_damage} damage!")
        opponent.take_damage(self.special_damage)
        return True


class Charizard(Pokemon):
    special_damage = 75
    def special_attack(self,opponent):
        if not self.can_special_attack():
            print("Cannot use special attack!")
            return False

        if not opponent.is_alive():
            print(f"{opponent.name} has already fainted!")
            return False

        self.energy -= 30

        print(f"{self.name} uses Flamethrower!")
        print(f"{self.name} attacks {opponent.name} for {self.special_damage} damage!")
        opponent.take_damage(self.special_damage)
        return True

class Blastoise(Pokemon):
    
    special_damage = 65
    def special_attack(self,opponent):
        
        if not self.can_special_attack():
            print("Cannot use special attack!")
            return False

        if not opponent.is_alive():
            print(f"{opponent.name} has already fainted!")
            return False

        self.energy -= 30



        print(f"{self.name} uses Hydro Pump!")
        print(f"{self.name} attacks {opponent.name} for {self.special_damage} damage!")
        opponent.take_damage(self.special_damage)
        return True


def battle(pokemon1, pokemon2):

    current_pokemon = random.choice([pokemon1, pokemon2])

    print(f"{current_pokemon.name} will attack first!")

    if current_pokemon == pokemon1:
        opponent = pokemon2
    else:
        opponent = pokemon1

    while pokemon1.is_alive() and pokemon2.is_alive():

        print(f"\n{current_pokemon.name}'s turn!")
        print("1. Normal Attack")
        print("2. Special Attack")
        print("3. Restore Energy")

        choice = input("Choose your action: ")

        if choice == "1":
            success = current_pokemon.attack(opponent)

            if not success:
                continue

        elif choice == "2":
            success = current_pokemon.special_attack(opponent)

            if not success:
                continue

        elif choice == "3":
            current_pokemon.restore_energy(20)

        else:
            print("Invalid choice!")
            continue

        print("\n--- Battle Status ---")
        pokemon1.show_status()
        print()
        pokemon2.show_status()

        current_pokemon, opponent = opponent, current_pokemon

    if pokemon1.is_alive():
        print(f"{pokemon1.name} wins the battle!")
    else:
        print(f"{pokemon2.name} wins the battle!")


pikachu = Pikachu("Pikachu", 100, 40, 10)
charizard = Charizard("Charizard", 150, 50, 20)
blastoise = Blastoise("Blastoise", 150, 50, 20)

battle(pikachu, charizard)
