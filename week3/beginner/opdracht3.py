print('geef mij twee cijfers en ik zeg of de een kleiner, groter of gelijk is aan de ander!')

print('Wat is je eerste cijfer?:')
nummer_1 = input()
print('Wat is je tweede cijfer?:')
nummer_2 = input()

if int(nummer_1) > int(nummer_2):
    print(f'{nummer_1} is groter dan {nummer_2}')
elif int(nummer_1) < int(nummer_2):
    print(f'{nummer_2} is groter dan {nummer_1}')
elif int(nummer_1) == int(nummer_2):
    print(f'{nummer_1} en {nummer_2} zijn hetzelfde!')