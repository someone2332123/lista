def listaba(meret: int):
    szavak = []
    db = 0
    for i in range (meret):
        szo = input("Szó: ")
        if len(szo) == 5:
            db += 1
        szavak.append(szo)
    print(szavak, f"\n5 betűsek száma: {db}")