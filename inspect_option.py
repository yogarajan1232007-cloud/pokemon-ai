from cg.game import battle_start, battle_select, battle_finish
from cg.api import to_observation_class

with open("deck.csv") as f:
    deck = [int(x.strip()) for x in f]

obs_dict, _ = battle_start(deck, deck)

step = 0

while obs_dict is not None and step < 15:
    obs = to_observation_class(obs_dict)

    if obs.select:
        print(f"\nSTEP {step}")

        for i, option in enumerate(obs.select.option):
            print(f"Option {i}")
            print(option)
            print(vars(option))
            print("-" * 50)

        action = list(range(min(obs.select.maxCount, len(obs.select.option))))
        obs_dict = battle_select(action)
    else:
        break

    step += 1

battle_finish()