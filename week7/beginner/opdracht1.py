print("Hallo!")

while True:
    try:
        leeftijd = int(input("Hoe oud ben jij?\n"))
        break
    except ValueError:
        print("Voer een geheel getal in graag!")