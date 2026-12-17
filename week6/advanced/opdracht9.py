class Persoon:
    def __init__(self, naam):
        self.naam = naam

    def info(self):
        print(self.naam)

nm = Persoon("Daniël")
nm.info()
