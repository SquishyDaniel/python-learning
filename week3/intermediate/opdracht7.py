print('Hoe oud ben jij?')
leeftijd = input()

ID = input('Heb jij een geldig ID bij je? ja of nee?\n')

if int(leeftijd) >= 18 and ID == "ja":
    print('Top! dan mag jij dit product kopen!')
else:
    print('Sorry, maar als je onder 18 bent of geen legitimatie bewijs heb mag jij dit niet kopen!')
