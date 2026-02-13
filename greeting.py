""" Kirjuta programm, mis küsib kasutajalt tema perekonnanime ja sugu (vali „m“ või „n“).
Programm tervitab kasutajat vastavalt soole:
Kui kasutaja valib „m“, väljasta: „Tere, härra [Perekonnanimi]!“
Kui kasutaja valib „n“, väljasta: „Tere, proua [Perekonnanimi]!“
Kui kasutaja sisestab midagi muud, väljasta: „Tere tulemast, [Perekonnanimi]! (sugu ei olegi tähtis).“ """

#Algus
#Küsi kasutajalt perekonnanimi
#Salvesta perekonnanimi muutujasse
#Küsi kasutajalt sugu („m“ või „n“)
#Salvesta sugu muutujasse

#Kui sugu on „m“, siis väljasta: „Tere, härra [Perekonnanimi]!“
#Muidu, kui sugu on „n“, siis väljasta: „Tere, proua [Perekonnanimi]!“
#Muidu (kui sisestus ei olnud õige), siis väljasta: „Tere tulemast, [Perekonnanimi]! (sugu ei olegi tähtis).“
#Lõpeta programm. 
perekonnanimi = input("Sisesta oma perekonnanimi:")
sugu = input("Sisesta oma sugu (m/n):")
if sugu == "m":
    print("Tere härra " + perekonnanimi + "!")
elif sugu == "n":
    print("Tere proua " + perekonnanimi + "!")
else:
    print("Tere tulemast, " + perekonnanimi + "! (sugu ei olegi tähtis).")
