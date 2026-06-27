from cg.game import battle_start, battle_select, battle_finish
import pprint

with open("deck.csv") as f:
    deck = [int(x.strip()) for x in f]

obs, _ = battle_start(deck, deck)

for step in range(15):

    print("=" * 70)
    print("STEP", step)

    current = obs["current"]

    me = current["players"][current["yourIndex"]]

    print("\nHAND")
    pprint.pp(me["hand"])

    print("\nACTIVE")
    pprint.pp(me["active"])

    print("\nBENCH")
    pprint.pp(me["bench"])

    print("\nDISCARD")
    pprint.pp(me["discard"])

    select = obs["select"]

    if select is None:
        break

    opts = select["option"]

    action = list(range(min(select["maxCount"], len(opts))))

    obs = battle_select(action)

battle_finish()