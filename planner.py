KYOGRE = 721
SNOVER = 722
MEGA_ABOMASNOW = 723


def active_pokemon(me):
    if me.active:
        return me.active[0]
    return None


def pokemon_needs_energy(pokemon):

    if pokemon is None:
        return False

    energy = len(pokemon.energyCards)

    if pokemon.id == SNOVER:
        return energy < 2

    if pokemon.id == MEGA_ABOMASNOW:
        return energy < 3

    if pokemon.id == KYOGRE:
        return energy < 3

    return False


def best_energy_target(me):

    active = active_pokemon(me)

    if active and pokemon_needs_energy(active):
        return active.serial

    for pokemon in me.bench:

        if pokemon_needs_energy(pokemon):
            return pokemon.serial

    return None


def best_evolution_target(me):
    """
    Prefer evolving the Active Snover.
    Otherwise evolve a Benched Snover.
    """

    active = active_pokemon(me)

    if active and active.id == SNOVER:
        return active.serial

    for pokemon in me.bench:
        if pokemon.id == SNOVER:
            return pokemon.serial

    return None