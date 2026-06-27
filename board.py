from evaluation import (
    active_energy,
    active_hp,
    hand_size,
    bench_count,
)

ACTIVE_AREA = 4
BENCH_AREA = 5


def get_target_pokemon(me, option):
    """
    Return the Pokémon affected by an option.
    """

    if option.inPlayArea == ACTIVE_AREA:

        if me.active:
            return me.active[0]

        return None

    if option.inPlayArea == BENCH_AREA:

        if option.inPlayIndex is None:
            return None

        if option.inPlayIndex < len(me.bench):
            return me.bench[option.inPlayIndex]

    return None


def energy_count(pokemon):
    """
    Return number of Energy attached to a Pokémon.
    """

    if pokemon is None:
        return 0

    return len(pokemon.energyCards)


def is_active(option):
    """
    Is the target the Active Pokémon?
    """

    return option.inPlayArea == ACTIVE_AREA


def is_bench(option):
    """
    Is the target a Benched Pokémon?
    """

    return option.inPlayArea == BENCH_AREA