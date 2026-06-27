from cg.game import battle_start, battle_finish

with open("deck.csv") as f:
    deck = [int(x.strip()) for x in f.readlines()]

obs, _ = battle_start(deck, deck)

print("=" * 60)
print("OBSERVATION KEYS")
print("=" * 60)

for key in obs.keys():
    print(key)

print("\n")

print("=" * 60)
print("CURRENT")
print("=" * 60)

print(obs.get("current"))

battle_finish()