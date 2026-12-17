    print(f"{current_pokemon.name} will start the battle!")

        if current_pokemon == pokemon1:
            opponent = pokemon2
        else:
            opponent = pokemon1

        current_pokemon.attack(opponent)
        pikachu.show_status()
        charizard.show_status()
