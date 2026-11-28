print('Geef mij een nummer en ik zeg je of het positief, negatief of nul is!')

print('Wat is je nummer?')
nummer = input()

if int(nummer) > 0:
    print(f'{nummer} is een positief getal!')
elif int(nummer) < 0:
    print(f'{nummer} is een negatief getal!')
elif int(nummer) == 0:
    print(f'{nummer} is nul!')

