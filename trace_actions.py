from cg.game import battle_start, battle_select, battle_finish
import pprint

with open("deck.csv") as f:
    deck = [int(x.strip()) for x in f]

obs, _ = battle_start(deck, deck)

step = 0

while obs is not None and step < 15:
    print("=" * 70)
    print("STEP", step)

    me = obs["current"]["players"][obs["current"]["yourIndex"]]

    print("\nHAND")
    for i, card in enumerate(me["hand"]):
        print(i, card)

    print("\nOPTIONS")
    if obs["select"]:
        for i, opt in enumerate(obs["select"]["option"]):
            print(i, opt)

        action = list(range(min(obs["select"]["maxCount"],
                                len(obs["select"]["option"]))))
        obs = battle_select(action)
    else:
        break

    step += 1

battle_finish()