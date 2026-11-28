print('Hey! wat is de prijs van jou product?')
prijs = input()
prijs_berekening = float(prijs) / 100 * 10
decimaal = f"{prijs_berekening:.2f}"

lidmaadschap = input("Heb jij een lidmaadschap? ja of nee?\n")

if lidmaadschap == "nee":
    print (f'jou prijs is €{prijs}')
elif lidmaadschap == "ja":
    print(f'De prijs is {decimaal}')
else:
    print('Voer ja of nee in aub!')

