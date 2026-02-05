from engine.enums import Color

def enleve(l, i):
    return l[:i] + l[i+1:]

def compte(l, c):
    return sum(1 for x in l if x == c)

def verifie(L, rep):
    L = L.copy()
    rep = rep.copy()
    res = []

    i = 0
    while i < len(L):
        if L[i] == rep[i]:
            res.append(Color.BLACK)
            L = enleve(L, i)
            rep = enleve(rep, i)
        else:
            i += 1

    for c in list(Color):
        nb_L = compte(L, c)
        nb_rep = compte(rep, c)
        for _ in range(min(nb_L, nb_rep)):
            res.append(Color.WHITE)

    return res

def incompatible(historique, proposition):
    for guess, resultat in historique:
        if verifie(guess, proposition) != resultat:
            return guess
    return None