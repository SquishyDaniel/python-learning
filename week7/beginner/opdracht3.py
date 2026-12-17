while True:
    try:
        leeftijd = int(input("Hoe oud ben jij?\n"))
        break
    except ValueError:
        print("Ongeldige invoer")
        break


