from cg.game import battle_start, battle_select, battle_finish
from cg.api import to_observation_class, OptionType

with open("deck.csv") as f:
    deck = [int(x.strip()) for x in f]

obs, _ = battle_start(deck, deck)

step = 0

while obs is not None:

    obs_obj = to_observation_class(obs)

    if obs_obj.select:

        me = obs_obj.current.players[obs_obj.current.yourIndex]

        for option in obs_obj.select.option:

            if option.type == OptionType.RETREAT:

                print("=" * 50)
                print("STEP", step)
                print("RETREAT OPTION")
                print(option)

                print("\nACTIVE")
                print(me.active)

                print("\nBENCH")
                for i, p in enumerate(me.bench):
                    print(i, p)

                input("Press Enter...")

    if obs_obj.select is None:
        action = deck
    elif len(obs_obj.select.option) == 0:
        action = []
    else:
        action = [0]

    obs = battle_select(action)
    step += 1

battle_finish()