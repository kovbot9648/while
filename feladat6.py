print("[1, 12]-es intervallumon 20 darab szamot fogok eloallitani veletlenszeruen,viszont csak 3-mal oszthatoakat fogok kiirni,es el fogom mondani hany ilyen szam volt")
import random

db = 0
szamlalo = 0
print("3-mal osztható számok:")

while szamlalo < 20:
    szam = random.randint(1, 12)
    if szam % 3 == 0:
        print(szam)
        db += 1
    szamlalo += 1

print("Összesen ennyi volt",db)