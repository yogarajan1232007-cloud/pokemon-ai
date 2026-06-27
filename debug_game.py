from cg.game import battle_start, battle_select, battle_finish
from main import agent

# Load deck
with open("deck.csv") as f:
    deck = [int(x.strip()) for x in f.readlines()]

print("Starting battle...")

obs, start_data = battle_start(deck, deck)

step = 0

while obs is not None:

    print("\n==============================")
    print("STEP:", step)
    print("==============================")

    current = obs.get("current", {})
    players = current.get("players", [])

    if players:
        me = players[current["yourIndex"]]

        print("Deck Count :", me["deckCount"])
        print("Hand Count :", me["handCount"])
        print("Active     :", me["active"])
        print("Bench      :", me["bench"])
        print("Discard    :", me["discard"])

    select = obs.get("select")

    if select is None:
        print("No selection required.")
        break

    print()
    print("Max Count :", select["maxCount"])
    print("Options   :", len(select["option"]))

    for i, option in enumerate(select["option"]):
        print(f"[{i}] {option}")

    # Call YOUR agent
    action = agent(obs)

    print("Chosen:", action)

    if len(select["option"]) == 0:
        break

    obs = battle_select(action)

    step += 1

battle_finish()