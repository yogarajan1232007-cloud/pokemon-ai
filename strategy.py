from cg.api import OptionType
from board import get_target_pokemon, energy_count
from evaluation import active_energy, hand_size

# -----------------------------
# Card IDs
# -----------------------------
KYOGRE = 721
SNOVER = 722
MEGA_ABOMASNOW = 723

MEGA_SIGNAL = 1145
MAXIMUM_BELT = 1158
CYRANO = 1205
LILLIE = 1227
WAITRESS = 1235

# -----------------------------
# Attack IDs
# -----------------------------
RIPTIDE = 1042
SWIRLING_WAVES = 1043
BEAT = 1044
ICY_SNOW = 1045
HAMMER_LANCHE = 1046
FROST_BARRIER = 1047


# ==========================================================
# Helper Functions
# ==========================================================

def hand_contains(me, card_id):
    return any(card.id == card_id for card in me.hand)


def active_pokemon(me):
    if me.active:
        return me.active[0]
    return None


def has_mega(me):

    if hand_contains(me, MEGA_ABOMASNOW):
        return True

    active = active_pokemon(me)

    if active and active.id == MEGA_ABOMASNOW:
        return True

    return any(p.id == MEGA_ABOMASNOW for p in me.bench)


def has_snover(me):

    if hand_contains(me, SNOVER):
        return True

    active = active_pokemon(me)

    if active and active.id == SNOVER:
        return True

    return any(p.id == SNOVER for p in me.bench)


def needs_energy(me):

    active = active_pokemon(me)

    if active is None:
        return False

    energy = active_energy(me)

    if active.id == SNOVER:
        return energy < 2

    if active.id == MEGA_ABOMASNOW:
        return energy < 3

    if active.id == KYOGRE:
        return energy < 3

    return False


# ==========================================================
# Strategy
# ==========================================================

def score_attack(option, me):

    attack = option.attackId
    energy = active_energy(me)

    if attack == FROST_BARRIER:
        return 10000

    if attack == SWIRLING_WAVES:
        return 9800 if energy >= 3 else 100

    if attack == HAMMER_LANCHE:
        return 9600 if energy >= 2 else 100

    if attack == ICY_SNOW:
        return 9300

    if attack == BEAT:
        return 9000

    if attack == RIPTIDE:
        return 8800

    return 5000


def score_evolve(option, me):

    active = active_pokemon(me)

    if active is None:
        return 5000

    if active.id == SNOVER:
        return 9900

    return 9000


def score_attach(option, me):

    pokemon = get_target_pokemon(me, option)

    if pokemon is None:
        return 0

    energy = energy_count(pokemon)

    active = active_pokemon(me)

    # -----------------------------
    # Prefer Active Pokémon first
    # -----------------------------
    if active and pokemon.serial == active.serial:

        if pokemon.id == MEGA_ABOMASNOW:
            return 10000 if energy < 3 else 200

        if pokemon.id == SNOVER:
            return 9800 if energy < 2 else 200

        if pokemon.id == KYOGRE:
            return 9600 if energy < 3 else 200

    # -----------------------------
    # Bench Pokémon
    # -----------------------------
    if pokemon.id == MEGA_ABOMASNOW:
        return 9300 if energy < 3 else 100

    if pokemon.id == SNOVER:
        return 9100 if energy < 2 else 100

    if pokemon.id == KYOGRE:
        return 9000 if energy < 3 else 100

    return 100


def score_play(option, me):

    if option.index is None:
        return 6000

    if option.index >= len(me.hand):
        return 6000

    card = me.hand[option.index]

    if card.id == MAXIMUM_BELT:
        return 9800

    if card.id == MEGA_SIGNAL:

        if has_mega(me):
            return 200

        return 9700

    if card.id == CYRANO:

        if has_mega(me) and has_snover(me):
            return 100

        return 9600

    if card.id == WAITRESS:

        if needs_energy(me):
            return 9500

        return 500

    if card.id == LILLIE:

        if hand_size(me) <= 3:
            return 9300

        return 6500

    return 6000


def score_retreat(option, me):

    active = active_pokemon(me)

    if active is None:
        return 100

    if len(me.bench) == 0:
        return 100

    if active.hp <= 40:
        return 9000

    return 100