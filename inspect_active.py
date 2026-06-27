from cg.game import battle_start, battle_select, battle_finish

with open("deck.csv") as f:
    deck = [int(x.strip()) for x in f.readlines()]

obs, _ = battle_start(deck, deck)

step = 0

while obs is not None:

    current = obs["current"]
    me = current["players"][current["yourIndex"]]

    if me["active"]:
        print("=" * 60)
        print("STEP", step)
        print(me["active"][0])

    select = obs["select"]

    if select is None:
        break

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