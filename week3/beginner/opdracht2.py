print('Hey hoe oud ben jij?')

cijfer = input()

if int(cijfer) <= 13:
    print(f'Oh jij bent {cijfer} jaar oud? dan ben jij een kind')
elif int(cijfer) <= 17:
    print(f'Oh jij bent {cijfer} jaar oud? dan ben jij een tiener')
elif int(cijfer) >= 18:
    print(f'Oh jij bent {cijfer} jaar oud? dan ben jij volwassen')