def active_pokemon(me):
    if me.active:
        return me.active[0]
    return None


def active_hp(me):
    active = active_pokemon(me)

    if active is None:
        return 0

    return active.hp


def active_energy(me):
    active = active_pokemon(me)

    if active is None:
        return 0

    return len(active.energyCards)


def bench_count(me):
    return len(me.bench)


def hand_size(me):
    return len(me.hand)