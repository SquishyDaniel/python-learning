

def schrikkeljaar(jaar):
    if (jaar % 4 == 0 and jaar % 100 != 0) or (jaar % 400 == 0):
        return True
    else:
        return False

jaar = int(input('Geef mij een jaartal:'))

if schrikkeljaar(jaar):
    print(f'{jaar} is een schrikkeljaar!')
else:
    print(f'{jaar} is geen schrikkeljaar!')



