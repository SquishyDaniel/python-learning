#leeftijd = input("Wat is je leeftijd? ")
#volgend_jaar = leeftijd + 1
#print(volgend_jaar)

# Er was een error omdat het word gelezen als string inplaats van een nummer dus kan er niks uitgerekend worden.
# Je fixed did door int(leeftijd) te doen.

leeftijd = input("Wat is je leeftijd? ")
volgend_jaar = int(leeftijd) + 1
print(volgend_jaar)
