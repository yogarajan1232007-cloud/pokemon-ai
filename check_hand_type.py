from cg.game import battle_start, battle_select, battle_finish
from cg.api import to_observation_class

with open("deck.csv") as f:
    deck = [int(x.strip()) for x in f.readlines()]

obs, _ = battle_start(deck, deck)

step = 0

while obs is not None:

    obj = to_observation_class(obs)

    if obj.current.players[obj.current.yourIndex].hand:
        hand = obj.current.players[obj.current.yourIndex].hand

        print("STEP:", step)
        print(type(hand[0]))
        print(hand[0])
        break

    select = obs["select"]

    if select is None:
        break

    options = select["option"]

    if len(options) == 0:
        action = []
    else:
        action = list(range(min(select["maxCount"], len(options))))

    obs = battle_select(action)
    step += 1

battle_finish()