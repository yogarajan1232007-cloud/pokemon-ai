from cg.api import OptionType

from strategy import (
    score_attack,
    score_attach,
    score_evolve,
    score_play,
    score_retreat,
)


def score_option(option, me):
    """
    Dispatch every option to its own strategy function.
    """

    # -------------------------
    # ATTACK
    # -------------------------
    if option.type == OptionType.ATTACK:
        return score_attack(option, me)

    # -------------------------
    # PLAY TRAINER / ITEM
    # -------------------------
    if option.type == OptionType.PLAY:
        return score_play(option, me)

    # -------------------------
    # ATTACH ENERGY
    # -------------------------
    if option.type == OptionType.ATTACH:
        return score_attach(option, me)

    # -------------------------
    # EVOLVE
    # -------------------------
    if option.type == OptionType.EVOLVE:
        return score_evolve(option, me)

    # -------------------------
    # RETREAT
    # -------------------------
    if option.type == OptionType.RETREAT:
        return score_retreat(option, me)

    # -------------------------
    # ABILITY
    # -------------------------
    if option.type == OptionType.ABILITY:
        return 8000

    # -------------------------
    # DISCARD
    # -------------------------
    if option.type == OptionType.DISCARD:
        return 500

    # -------------------------
    # END TURN
    # -------------------------
    if option.type == OptionType.END:
        return -10000

    # -------------------------
    # CARD SELECTION
    # -------------------------
    if option.type == OptionType.CARD:
        return 6000

    # -------------------------
    # TOOL CARD
    # -------------------------
    if option.type == OptionType.TOOL_CARD:
        return 6500

    # -------------------------
    # ENERGY CARD
    # -------------------------
    if option.type == OptionType.ENERGY_CARD:
        return 6500

    # -------------------------
    # ENERGY
    # -------------------------
    if option.type == OptionType.ENERGY:
        return 6500

    # -------------------------
    # YES / NO
    # -------------------------
    if option.type == OptionType.YES:
        return 5000

    if option.type == OptionType.NO:
        return 4900

    # -------------------------
    # NUMBER
    # -------------------------
    if option.type == OptionType.NUMBER:
        return 4000

    # -------------------------
    # SKILL
    # -------------------------
    if option.type == OptionType.SKILL:
        return 7000

    # -------------------------
    # SPECIAL CONDITION
    # -------------------------
    if option.type == OptionType.SPECIAL_CONDITION:
        return 4000

    return 0