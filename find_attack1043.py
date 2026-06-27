from cg.api import all_attack

for attack in all_attack():
    if attack.attackId == 1043:
        print(attack)
        break