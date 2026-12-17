class Klant:
    def __init__ (self, klanten_id, naam, telefoonnummer):
        self.klanten_id = klanten_id
        self.naam = naam
        self.telefoonnummer = telefoonnummer

    def __str__(self):
         return f" id = {i.klanten_id},\n naam = {i.naam},\n telefoonnummer = {i.telefoonnummer} \n"

    def telefoonnummer_lengte(self):
        telefoonnummer_string = str(self.telefoonnummer)
        if len(telefoonnummer_string) == 10:
            self.telefoonnummer()
        else:
            print("Sorry, maar je telefoonnummer moet 10 cijfers hebben!")



klanten_lijst = []

klant1 = Klant("1", "Daniël", "0611111111")
klanten_lijst.append(klant1)

klant2 = Klant("2", "Bart", "0622222222")
klanten_lijst.append(klant2)

klant3 = Klant("3", "Piet", "0633333333")
klanten_lijst.append(klant3)

klant4 = Klant("4", "Bartholemeul", "0644444444")
klanten_lijst.append(klant4)

klant5 = Klant("5", "Fred", "0655555555")
klanten_lijst.append(klant5)

klant1.telefoonnummer_lengte()
klant2.telefoonnummer_lengte()
klant3.telefoonnummer_lengte()
klant4.telefoonnummer_lengte()
klant5.telefoonnummer_lengte()


for i in klanten_lijst:
    print(i)

#Kom hier later nog op terug

