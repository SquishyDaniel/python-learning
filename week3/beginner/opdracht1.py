print('Hoi! geef mij een cijfer en ik zeg of het voldoende of onvoeldoende is')

cijfer = input()

if float(cijfer) >= 5.5:
    print(f'{cijfer} is een voldoende!')
else:
    print(f'{cijfer} is een onvoldoende >:(')