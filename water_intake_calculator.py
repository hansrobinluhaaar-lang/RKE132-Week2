""" Arstid soovitavad juua päevas 2 liitrit vett.
Kirjuta programm, mis küsib kasutajalt, kui palju klaase vett ta juba joonud on. Oletame, et üks klaas = 250 ml.
Programm arvutab, mitu protsenti päevanormist on täidetud, ja annab tagasisidet:
Kui protsent < 50: väljasta: „Joo rohkem vett, keha vajab seda!“
Kui protsent < 100: väljasta: „Tubli, jätka samas vaimus!“
Kui protsent ≥ 100: väljasta: „Suurepärane, oled oma päevase eesmärgi täitnud!“
 """

#Algus
#Päevanorm on 2 liitrit, mis on 2000 ml päevanorm = 2000
#Küsi: "Mitu klaasi vett sa oled täna joonud? (1 klaas = 250 ml)
# Salvesta vastus muutujasse klaasid
# Arvuta:
# protsent = klaasid * 250 / päevanorm * 100
#Kui protsent < 50, siis väljasta: „Joo rohkem vett, keha vajab seda!“
#Muidu, kui protsent < 100, siis väljasta: „Tubli, jätka samas vaimus!“
#Muidu (kui protsent >= 100), siis väljasta: „Suurepärane, oled oma päevase eesmärgi täitnud!“
#Lõpeta programm.

paevanorm = 2000
klaasid = int(input("Mitu klaasi vett sa oled täna joonud?"))
protsent = (klaasid * 250 / paevanorm) * 100
if protsent < 50:
    print("Joo rohkem vett, keha vajab seda!")
elif protsent < 100:
    print("Tubli, jätka samas vaimus!") 
else: 
    print("Suurepärane, oled oma päevase eesmärgi täitnud!")