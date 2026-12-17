while True:
    try:
        getal = int(input("Geef mij een cijfer!\n"))
        break
    except ValueError:
        print("Voer een geheel getal in graag!")