from cg.game import battle_start, battle_select, battle_finish

with open("deck.csv") as f:
    deck = [int(x.strip()) for x in f.readlines()]

obs, _ = battle_start(deck, deck)

step = 0

while obs is not None:

    print("=" * 60)
    print("STEP", step)

    current = obs["current"]
    me = current["players"][current["yourIndex"]]

    print("\nHAND")

    for i, card in enumerate(me["hand"]):
        print(i, card)

    select = obs["select"]

    if select is None:
        break

    print("\nPLAY OPTIONS")

    for option in select["option"]:
        if option["type"] == 7:
            print(option)

    options = select["option"]

    if len(options) == 0:
        action = []
    else:
        action = list(range(min(select["maxCount"], len(options))))

    try:
        obs = battle_select(action)
    except:
        break

    step += 1

battle_finish()