class Persoon:
    def __init__(self, naam, leeftijd):
        self.naam = naam
        self.leeftijd = leeftijd

    def info(self):
        print(f"Naam: {self.naam} \t Leeftijd: {self.leeftijd}")

    def begroet(self):
        print(f"Hoi ik ben {self.naam}!")

nm = Persoon("Daniël", "21")
nm.info()