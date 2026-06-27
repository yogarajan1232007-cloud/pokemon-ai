from cg.game import battle_start, battle_select, battle_finish

with open("deck.csv") as f:
    deck = [int(x.strip()) for x in f]

obs, _ = battle_start(deck, deck)

step = 0

while obs is not None:
    select = obs.get("select")

    if select:
        for option in select["option"]:
            if option.get("type") == 13:
                print(f"STEP {step}: {option}")

    if select is None:
        break

    action = list(range(min(select["maxCount"], len(select["option"]))))

    obs = battle_select(action)
    step += 1

battle_finish()