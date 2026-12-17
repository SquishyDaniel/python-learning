#Foute code

#while True:
    #try:
        #nummer1 = int(input("Eerste nummer:\n"))
        #nummer2 = int(input("Tweede nummer:\n"))
        #som = nummer1 / nummer2
        #print(f"{nummer1} / {nummer2} = {som}")
        #break
    #except:
        #print("Voer een geheel getal in graag!")


#gefixed
while True:
    try:
        nummer1 = int(input("Eerste nummer:\n"))
        nummer2 = int(input("Tweede nummer:\n"))
        som = nummer1 / nummer2
        print(f"{nummer1} / {nummer2} = {som}")
        break
    except ZeroDivisionError:
        print("Voer een geheel getal in graag!")
        break
    except ValueError:
        print("Voer een geheel getal in graag!")
        break