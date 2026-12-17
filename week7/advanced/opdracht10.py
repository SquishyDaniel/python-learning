while True:
    try:
        nummer = int(input("Geef mij een nummer tussen de 1 en de 10!\n"))
        if nummer <= 10:
            print(f"{nummer} is tussen de 1 en de 10!")
            break
    except ValueError:
        print("Voer een nummer tussen de 1 en 10 in graag")

