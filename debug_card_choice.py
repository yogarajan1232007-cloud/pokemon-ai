from pprint import pprint

from cg.game import battle_start, battle_select, battle_finish
from cg.api import to_observation_class, OptionType


with open("deck.csv") as f:
    deck = [int(x.strip()) for x in f]


obs, _ = battle_start(deck, deck)

step = 0

while obs is not None:

    obs_obj = to_observation_class(obs)

    print("=" * 70)
    print("STEP", step)

    if obs_obj.select is not None:

        me = obs_obj.current.players[obs_obj.current.yourIndex]

        print("\nHAND")

        for i, card in enumerate(me.hand):
            print(i, card)

        print("\nOPTIONS")

        for i, option in enumerate(obs_obj.select.option):

            print("-" * 60)
            print("OPTION", i)
            print(option)

            print("TYPE:", option.type)

            print("\nATTRIBUTES")

            for name in dir(option):

                if name.startswith("_"):
                    continue

                try:
                    value = getattr(option, name)
                    print(f"{name}: {value}")
                except:
                    pass

    # -------------------------
    # Baseline action
    # -------------------------

    if obs_obj.select is None:
        action = deck

    elif len(obs_obj.select.option) == 0:
        action = []

    else:
        action = [0]

    obs = battle_select(action)

    step += 1

battle_finish()