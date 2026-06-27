from cg.api import all_card_data

wanted = {1042,1044,1045,1046,1047}

for card in all_card_data():
    for atk in card.attacks:
        if atk in wanted:
            print(card.name)
            print(card)
            print()