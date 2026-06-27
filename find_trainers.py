from cg.api import all_card_data

trainer_ids = {1145, 1158, 1205, 1227, 1235}

for card in all_card_data():
    if card.cardId in trainer_ids:
        print(card)
        print("-" * 60)