#Ik voorspel dat dat hij dan "ongeldig getal" print als je hell0 invoert
try:
    getal = int(input("Geef een getal: "))
except ValueError:
    print("Ongeldig getal")
print(getal)