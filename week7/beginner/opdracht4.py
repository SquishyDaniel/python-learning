print("Hallo!")

while True:
    try:
        leeftijd = int(input("Hoe oud ben jij?\n"))
        break
    except ValueError:
        print("Voer een geheel getal in graag!")


# Als ik Tekst in plaats van cijfers invoer of een lege enter dan vraagt het om een geheel getal en vraagt hij weer opnieuw naar mij leeftijd.