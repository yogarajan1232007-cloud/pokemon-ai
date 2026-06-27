from cg.api import all_attack

wanted = {1042, 1044, 1045, 1046, 1047}

for attack in all_attack():
    if attack.attackId in wanted:
        print(attack)