from cg.api import all_card_data, all_attack

cards = all_card_data()

print("Cards:", len(cards))
print()

for c in cards[:5]:
    print(c)

print()

attacks = all_attack()

print("Attacks:", len(attacks))
print()

for a in attacks[:10]:
    print(a)