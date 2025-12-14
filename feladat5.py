print("Most egy paros szamot fogok bekerni toled!")

szam = int(input("Kerlek adj meg egy paros szamot: "))

while szam % 2 != 0:
    print("Ez a szam paratlan,probald ujra!")
    szam = int(input("kerem adj meg egy PAROS szamot!: "))
    print("Gratulalok,ez egy paros szam")