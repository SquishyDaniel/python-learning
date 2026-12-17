while True:
    try:
        nummer1 = int(input("Eerste nummer:\n"))
        nummer2 = int(input("Tweede nummer:\n"))
        som = nummer1 / nummer2
        print(f"{nummer1} / {nummer2} = {som}")
        break
    except ValueError:
        print("Voer een geheel getal in graag!")
    except ZeroDivisionError:
        print("Voer een geldig getal in geen 0 graag!")
    finally:
        print("Klaar met rekenen!")