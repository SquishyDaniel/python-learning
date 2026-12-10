
class Klant:
    def __init__ (self, klanten_id, naam, telefoonnummer):
        self.klanten_id = klanten_id
        self.naam = naam
        self.telefoonnummer = telefoonnummer


klanten_lijst = []

klant1 = Klant("1", "Daniël", "0611111111" )
klanten_lijst.append(klant1)

klant2 = Klant("2", "Bart", "0622222222")
klanten_lijst.append(klant2)

klant3 = Klant("3", "Piet", "0633333333")
klanten_lijst.append(klant3)

klant4 = Klant("4", "Bartholemeul", "0644444444")
klanten_lijst.append(klant4)

klant5 = Klant("5", "Fred", "0655555555")
klanten_lijst.append(klant5)


def __str__():
    for i in klanten_lijst:
        return f" id = {i.klanten_id},\n naam = {i.naam},\n telefoonnummer = {i.telefoonnummer} \n"
print()

#Kom hier later nog op terug om te fixen












