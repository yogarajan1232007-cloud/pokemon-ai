from cg.api import all_attack

attacks = {a.attackId: a for a in all_attack()}

for aid in [1042,1044,1045,1046,1047]:
    a = attacks[aid]
    print("="*50)
    print("Attack ID:", aid)
    print("Name:", a.name)
    print("Damage:", a.damage)
    print("Energy:", a.energies)
    print("Text:", a.text)